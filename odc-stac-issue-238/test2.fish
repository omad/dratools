for bar in 1 2
    echo START LOOP
    set --show bar
    set -x bar $bar
    set --show bar
    echo
end
