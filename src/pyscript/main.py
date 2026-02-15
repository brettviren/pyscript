def main():
    #!/bin/bash
    
    # Idempotentized version of "uv {init,add} --script" that also assures a uv
    # shebang line and executable.
    
    usage () {
        cat <<EOF
    usage: pyscript <script> [dependency ... ]
    EOF
        exit1
    }
    
    # set -x
    
    script="$1" ; shift
    
    if [ -z "$script" ] ; then
        usage
    fi
    
    if [ ! -f "$script" ] ; then
        cat <<EOF > $script
    #!/usr/bin/env -S uv run --script
    # -*- python -*-
    EOF
    elif [ -z "$(head -1 "$script" | grep 'uv run')" ] ; then
        sed -i '1i#!/usr/bin/env -S uv run --script' "$script"
    fi
    if [ -z "$(grep '/// script' "$script")" ] ; then
        uv init --script "$script"
    fi
    chmod 755 "$script"
    if [ "$1" ] ; then
        uv add "$@" --script "$script"
    fi
    
    
    
    

if __name__ == '__main__':
    main()