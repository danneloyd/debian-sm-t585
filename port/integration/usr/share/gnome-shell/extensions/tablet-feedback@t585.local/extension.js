import Clutter from 'gi://Clutter';
import Gio from 'gi://Gio';
import GLib from 'gi://GLib';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';

export default class TabletFeedback extends Extension {
    enable() {
        this.last = 0;
        this.prefs = new Gio.Settings({schema_id: 'org.t585.Tablet'});
        this.banner = Main.messageTray._bannerBin;
        this.notice = this.banner.connect('child-added', () => {
            if (!Main.sessionMode.isLocked && this.prefs.get_boolean('notifications'))
                this.pulse('message-new-instant', 500);
        });
        this.tap = global.stage.connect('captured-event', (_stage, event) => {
            if (event.type() !== Clutter.EventType.TOUCH_BEGIN ||
                !Main.layoutManager.keyboardBox.visible ||
                !this.prefs.get_boolean('keyboard'))
                return Clutter.EVENT_PROPAGATE;
            const actor = global.stage.get_event_actor(event);
            if (actor && Main.layoutManager.keyboardBox.contains(actor)) {
                for (let key = actor; key; key = key.get_parent()) {
                    if (key.has_style_class_name?.('keyboard-key')) {
                        this.pulse('button-pressed', 40);
                        break;
                    }
                }
            }
            return Clutter.EVENT_PROPAGATE;
        });
    }

    pulse(name, delay) {
        const now = GLib.get_monotonic_time();
        if (now - this.last < delay * 1000)
            return;
        this.last = now;
        const hints = {profile: new GLib.Variant('s', 'quiet')};
        Gio.DBus.session.call('org.sigxcpu.Feedback', '/org/sigxcpu/Feedback',
            'org.sigxcpu.Feedback', 'TriggerFeedback',
            new GLib.Variant('(ssa{sv}i)', ['org.gnome.Shell', name, hints, -1]),
            null, Gio.DBusCallFlags.NONE, 1500, null, null);
    }

    disable() {
        if (this.tap) global.stage.disconnect(this.tap);
        if (this.notice) this.banner.disconnect(this.notice);
        this.tap = this.notice = 0;
        this.banner = null;
        this.prefs = null;
    }
}
