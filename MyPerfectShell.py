import shlex
import subprocess
import os
import find
import sort
from shell_intern_commands import intern_commands
from redirection import Redirection

def main_loop():
    global commands
    commands = intern_commands()
    redi = Redirection()
    user = os.getenv("USERNAME", "User")
    while True:
        try:
            x =input(f"{user}@myshell {os.getcwd()}~> ")
            if x and x.strip().lower()[:4] == 'exit':
                break
            else:
                answer = ''

                if "|" in x:
                    func1, func2 = x.split("|", 1)
                    result = pipe_handler(func1.strip(), func2.strip())
                    print(result)
                    continue

                if '>>' in x:
                    d = event_handle(x.split('>>')[0])
                    redi.red_in(d, x.split('>>')[1].strip(), '>>')
                elif '>' in x:
                    d = event_handle(x.split('>')[0])
                    redi.red_in(d,x.split('>')[1].strip(),'>')

                elif '<' in x:
                    cmd, infile = x.split('<', 1)
                    infile = infile.strip()
                    cont = redi.red_out(infile)
                    if cont:
                        answer = event_handle(cmd + ' ' + cont)

                else:
                    answer = event_handle(x)
                if answer:
                    print(answer)
        except Exception as err:
            subprocess.run('cmd /c', shell=True)
            continue

def event_handle(x):

    if x and x.split()[0].lower() == 'find':
        parts = x.split(maxsplit=2)
        if len(parts) < 3:
            return "FIND: missing arguments"
        pattern = parts[1].strip('"')
        text = parts[2]
        return "".join(find.find(text, pattern))



    elif x and x.split()[0].lower() == 'sort':
        parts = x.split(maxsplit=1)
        if len(parts) < 2:
            return "sort: missing arguments"
        text = parts[1]
        return "\n".join(sort.sort(text))

    elif x and x.split()[0].lower() == 'help':
        var = None
        if len(x.split()) > 1:
            var = x.split()[1]
        return commands.help(var)

    elif x and x.split()[0].lower() == 'echo':
        args = None
        if len(x.split()) > 1:
            args = x.split()[1:]
            return commands.echo(args)
        else:
            return('ECHO IS ON')


    elif x and x.split()[0].lower() == 'cd':
        if len(x.split()) > 1:
            path = x.split()[1].lower()
            return commands.cd(path)
        else:
            return(commands.cwd, '\n\n')

    elif x and x.split()[0].lower() in 'dir':
        if len(x.split()) < 2:
            return commands.dir_cmd()
        else:
            return commands.dir_cmd(x.split()[1:])

    elif x and x.split()[0].lower() in 'ls':
        if len(x.split()) < 2:
            return commands.ls()
        else:
            return commands.ls(x.split()[1:])

    elif x and x.split()[0].lower() == 'type':
        if len(x.split()) < 2:
            return('The syntax of the command is incorrect.')
        else:
            return commands.type(x.split()[1])

    elif x and x.split()[0].lower() == 'set':
        var, value,args = '', '',''
        if len(x.split(maxsplit=2)) == 3:
            args = x.split()[1]
            var = ' '.join(x.split()[2:])
            if '=' in var:
                value = var.split('=')[1]
                var = var.split('=')[0]

        elif len(x.split()) == 2:
            var = x.split()[1]
            if '=' in var:
                value = var.split('=')[1]
                var = var.split('=')[0]

        return commands.setW(args,var, value)

    elif x and x.split()[0].lower() == 'cls':
        return commands.cls()

    elif x and x.split()[0].lower() == 'copy':
        if len(x.split()) > 2:
            return commands.copy_file(x.split()[1], x.split()[2])
        else:
            return('No Sufficient Files')

    elif x and x.split()[0].lower() == 'move':
        if len(x.split()) > 2:
            return commands.move_file(x.split()[1], x.split()[2])
        else:
            return('No Sufficient Files')

    elif x and x.split()[0].lower() == 'ren':
        if len(x.split()) > 2:
            return commands.rename_file(x.split()[1], x.split()[2])
        else:
            return('No Sufficient Files')

    elif x and x.split()[0].lower() == 'del':
        if len(x.split()) > 1:
            return commands.del_file(x.split()[1])
        else:
            return('No Sufficient Files')

    elif x and x.split()[0].lower() == 'mkdir':
        if len(x.split()) > 1:
            return commands.mkdir(x.split()[1])
        else:
            return('No Path')

    elif x and x.split()[0].lower() == 'rmdir':
        if len(x.split()) > 1:
            return commands.rmdir(x.split()[1])
        else:
            return('No Path')

    elif x and (commands.is_in_path(x.split()[0]) or os.path.isfile(x.split()[0])) and 'ping' not in x:
        if len(x.split()) > 1:
            return commands.open_file(x.split()[0], x.split()[1:])
        else:
            return commands.open_file(x)

    elif not x:
        return

    else:
        subprocess.run('cmd /c' + x, shell=True)
        return(f'command {x} not found')


def resolve(cmd: str):
    parts = shlex.split(cmd)
    if not parts:  # Handle empty command
        return []

    script = parts[0]
    if script.endswith(".py") and not os.path.isabs(script):
        script = os.path.join(os.getcwd(), script)
    return ["python", script] + parts[1:]


def pipe_handler(func1: str, func2: str):
    cmd1 = resolve(func1)
    cmd2 = resolve(func2)

    if not cmd1 or not cmd2:
        return internal_pipe(func1, func2)

    try:
        p1 = subprocess.Popen(cmd1, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)
        p2 = subprocess.Popen(cmd2, stdin=p1.stdout, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)

        p1.stdout.close()

        out, err = p2.communicate()

        p1.wait()

        if p1.returncode != 0 or p2.returncode != 0:
            if err:
                print(f"Error output: {err.decode(errors='replace')}")
            return internal_pipe(func1, func2)

        return out.decode(errors="replace")

    except FileNotFoundError as e:
        return internal_pipe(func1, func2)
    except Exception as e:
        return internal_pipe(func1, func2)


def internal_pipe(func1: str, func2: str):

    try:
        output = event_handle(func1)
        return event_handle(func2 + " " + output)
    except NameError:
        return "Error: event_handle function not implemented"



if __name__ == '__main__':
    main_loop()