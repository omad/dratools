set -e val1

set -x val1 FDOO

for val1 in boo bar
    set --show val1
    echo $val1
    bash -c 'echo From Bash: $val1'

    set -x val1

    set -x val1 $val1
    set --show val1
    echo $val1
    bash -c 'echo From Bash: $val1'
end
