import Meta from 'gi://Meta';
import Shell from 'gi://Shell';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
export default class TabletKeys extends Extension {
    enable() {
        this.id = global.display.grab_accelerator('XF86MenuKB', Meta.KeyBindingFlags.IGNORE_AUTOREPEAT);
        if (!this.id) throw new Error('Menu is already bound');
        this.binding = Meta.external_binding_name_for_action(this.id);
        Main.wm.allowKeybinding(this.binding, Shell.ActionMode.NORMAL | Shell.ActionMode.OVERVIEW);
        this.handler = global.display.connect('accelerator-activated', (_d, id) => {
            if (id !== this.id) return;
            if (Main.keyboard.visible) Main.keyboard.close();
            else Main.keyboard.open(Main.layoutManager.focusIndex);
        });
    }
    disable() {
        if (this.handler) global.display.disconnect(this.handler);
        if (this.id) global.display.ungrab_accelerator(this.id);
        if (this.binding) Main.wm.allowKeybinding(this.binding, Shell.ActionMode.NONE);
        this.id = this.handler = 0;
    }
}
