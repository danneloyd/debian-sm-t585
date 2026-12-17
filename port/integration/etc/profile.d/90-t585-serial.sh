# Interactive bash normally ignores TERM. Release the USB login on shutdown.
case "$-" in
    *i*) if [ -n "${BASH_VERSION:-}" ] && [ "$(tty 2>/dev/null)" = /dev/ttyGS0 ]; then
             trap 'exit 0' TERM
         fi ;;
esac
