import Gio from 'gi://Gio';
import GLib from 'gi://GLib';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import * as Login from 'resource:///org/gnome/shell/misc/loginManager.js';
import {QuickToggle, SystemIndicator} from 'resource:///org/gnome/shell/ui/quickSettings.js';
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';

const led = 'rear:white:torch';
const level = '/sys/class/leds/' + led + '/brightness';
function read(path) {
    try { return GLib.file_get_contents(path)[1][0] === 49; }
    catch { return false; }
}
export default class Torch extends Extension {
    enable() {
        if (!GLib.file_test(level, GLib.FileTest.EXISTS)) return;
        this.panel = new SystemIndicator();
        this.button = new QuickToggle({
            title: 'Flashlight', toggleMode: false,
            gicon: new Gio.FileIcon({file: this.dir.get_child('torch-symbolic.svg')}),
        });
        this.button.connect('clicked', () => this.setLight(!read(level)));
        this.panel.quickSettingsItems.push(this.button);
        Main.panel.statusArea.quickSettings.addExternalIndicator(this.panel);
        this.sync();
        this.timer = GLib.timeout_add_seconds(GLib.PRIORITY_DEFAULT, 2, () => {
            this.sync();
            return GLib.SOURCE_CONTINUE;
        });
    }
    sync() {
        const on = read(level);
        this.button.checked = on;
        this.button.subtitle = on ? 'On' : 'Off';
        this.button.reactive = true;
    }
    async setLight(on) {
        try {
            const session = await Login.getLoginManager().getCurrentSessionProxy();
            if (on && !this.button) return;
            await Gio.DBus.system.call('org.freedesktop.login1', session.g_object_path,
                'org.freedesktop.login1.Session', 'SetBrightness',
                new GLib.Variant('(ssu)', ['leds', led, on ? 1 : 0]),
                null, Gio.DBusCallFlags.NONE, 2000, null);
        } catch (e) {
            console.error(e);
            if (this.button) Main.notify('Flashlight', 'Unable to change brightness');
        }
    }
    disable() {
        if (!this.panel) return;
        GLib.Source.remove(this.timer);
        if (read(level)) this.setLight(false);
        this.button.destroy();
        this.panel.destroy();
        this.panel = this.button = null;
    }
}
