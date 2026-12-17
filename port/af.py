from pathlib import Path
src=Path("../linux/drivers/media/platform/samsung/exynos7870-csis/exynos7870-csis.c")
s=Path("csis.base").read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub("#include <media/v4l2-async.h>", """#include <media/v4l2-async.h>
#include <linux/i2c.h>
#include <media/v4l2-ctrls.h>""")
sub("struct v4l2_subdev *sensor;", """struct v4l2_subdev *sensor;
	struct {
		struct i2c_client *lens;
		unsigned int step, best, best_score, low, ref, stale;
		u64 after;
		bool scanning;
	} af;""")
sub("/* ---------------------------------------------------------------- vb2 */", """/* The lens shares sensor IO power. Only use it between STREAMON and
 * STREAMOFF. No extra capture client or copy of the user's images. */
static bool rear_af = true;
module_param(rear_af, bool, 0644);
MODULE_PARM_DESC(rear_af, "Contrast autofocus on rear YUYV capture");

static int af_move(struct csis *c, int pos)
{
	struct device *dev = &c->af.lens->dev;
	struct v4l2_subdev *sd;
	struct v4l2_ctrl *ctrl;
	int ret = -ENODEV;

	device_lock(dev);
	if (dev->driver && !strcmp(dev->driver->name, "dw9807")) {
		sd = i2c_get_clientdata(c->af.lens);
		if (sd && sd->ctrl_handler) {
			ctrl = v4l2_ctrl_find(sd->ctrl_handler, V4L2_CID_FOCUS_ABSOLUTE);
			if (ctrl)
				ret = v4l2_ctrl_s_ctrl(ctrl, pos);
		}
	}
	device_unlock(dev);
	/* Reject queued exposures from before this move. */
	c->af.after = ktime_get_ns() + 70000000ULL;
	return ret;
}

static void af_close(struct csis *c)
{
	if (!c->af.lens)
		return;
	pm_runtime_put_sync(&c->af.lens->dev);
	put_device(&c->af.lens->dev);
	memset(&c->af, 0, sizeof(c->af));
}

static void af_open(struct csis *c)
{
	struct device_node *np;
	struct i2c_client *lens;

	if (c->id || !converted(c) || !READ_ONCE(rear_af))
		return;
	np = of_parse_phandle(c->sensor->dev->of_node, "lens-focus", 0);
	if (!np)
		return;
	lens = of_find_i2c_device_by_node(np);
	of_node_put(np);
	if (!lens)
		return;
	if (pm_runtime_resume_and_get(&lens->dev) < 0) {
		put_device(&lens->dev);
		return;
	}
	c->af.lens = lens;
	c->af.scanning = true;
	c->af.low = UINT_MAX;
	if (af_move(c, 208))
		af_close(c);
}

/* Score spatial gradients in the middle third. Keep clear of the
 * portrait bars and cap outliers. Only run from the dequeue path. */
static void af_frame(struct csis *c, const u8 *p, u64 stamp)
{
	unsigned int x, y, score = 0, pos;
	unsigned int w = c->fmt.width, h = c->fmt.height;
	const u8 *a;
	int dx, dy;

	if (!c->af.lens || stamp < c->af.after || !READ_ONCE(rear_af))
		return;
	for (y = h/3; y < 2*h/3; y += 3)
		for (x = w/3; x < 2*w/3; x += 3) {
			a = p + 2 * (y*w+x);
			dx = a[0] - a[2];
			dy = a[0] - a[2*w];
			score += min(dx*dx + dy*dy, 16384);
		}

	if (!c->af.scanning) {
		/* Avoid hunting in flat scenes and under transient motion. */
		c->af.after = stamp + 250000000ULL;
		if (score < c->af.ref / 2 && score > 20000)
			c->af.stale++;
		else
			c->af.stale = 0;
		if (c->af.stale < 5)
			return;
		c->af.stale = 0;
		c->af.scanning = true;
		c->af.step = c->af.best_score = 0;
		c->af.low = UINT_MAX;
		pos = 208;
	} else {
		/* 208..768 in steps of 80, then refine either side. */
		pos = c->af.step < 8 ? 208 + 80*c->af.step : c->af.ref;
		c->af.low = min(score, c->af.low);
		if (score > c->af.best_score) {
			c->af.best = pos;
			c->af.best_score = score;
		}
		c->af.step++;
		if (c->af.step < 8)
			pos = 208 + 80*c->af.step;
		else if (c->af.step == 8)
			pos = c->af.ref = max(208U, c->af.best) - 40;
		else if (c->af.step == 9)
			pos = c->af.ref = min(768U, c->af.ref + 80);
		else {
			c->af.scanning = false;
			pos = c->af.best_score > c->af.low + c->af.low/8 ?
				c->af.best : 368;
			c->af.ref = c->af.best_score;
			dev_dbg(c->dev, "rear AF selected %u\\n", pos);
		}
	}
	if (af_move(c, pos))
		af_close(c);
}

/* ---------------------------------------------------------------- vb2 */""")
sub("\n}\n}\nstatic int csis_queue_setup","\n}\n af_frame(c,(u8 *)base,vb->timestamp);\n}\nstatic int csis_queue_setup")
sub("goto err_hw;\n\n\treturn 0;","goto err_hw;\n\taf_open(csis);\n\treturn 0;")
sub("\tv4l2_subdev_disable_streams(csis->sensor,", "\taf_close(csis);\n\tv4l2_subdev_disable_streams(csis->sensor,")
src.write_text(s)

