import datetime
import os
import subprocess
import datetime
import shutil

My_path = 'MyFolder'
DEBUG = False
class intern_commands():
    def __init__(self):
        self.cwd = os.getcwd()
        self.extensions = {'.txt':'notepad','.py':'python'}
        self.commands = {
            'cd': "Change the current directory.\nUsage: cd <directory_path>\nExample: cd ..",
            'dir': "List the contents of a directory.\nUsage: dir [directory_path]\nExample: dir or dir C:\\Users",
            'set': "Get or set environment variables.\nUsage:\n  set VAR         # displays the value of VAR\n  set VAR VALUE   # sets VAR to VALUE\nExample: set PATH or set HOME C:\\Users\\YourName",
            'file': "Open or execute a file or command.\nUsage: <filename> [arguments]\nExample: python script.py or notepad notes.txt",
            'help': "Display help information about commands.\nUsage: help [command]\nExample: help cd",
        }

    def help(self,var):
        text = '\n'
        if not var:
            for k,v in self.commands.items():
                text += (f'----------------\n{' '*6}{k}\n----------------\n{v}')
        else:
            if var in self.commands:
                text += (f'----------------\n{' '*6}{var}\n----------------\n{self.commands[var]}')
            else:
                text += f'no param {var}'
        text +=('\n')
        return text

    def cls(self):
        os.system('cls')

    def cd(self, path):
        try:
            if not os.path.isabs(path):
                path = os.path.join(self.cwd, path)

            os.chdir(path)
            self.cwd = os.getcwd()
        except Exception as err:
            return(f'ERR: {err}')

    def dir_cmd(self,args=None):
        try:
            path = '.'
            if args:
                if len(args) == 2:
                    path = args[1].lower()
                    args = args[0]
                else:
                    if '/' in args[0]:
                        args = args[0]
                        print(args)
                    else:
                        path = args[0]
                        args = None


            text = ''
            counter = {'dir_cnt':0,'fil_cnt':0,'fil_size':0}
            dir = os.listdir(path)
            text += f"\n Directory of {os.path.abspath(path)}\n\n"
            for f in dir:
                full_path = os.path.join(path, f)
                stats = os.stat(full_path)
                mod_time = datetime.datetime.fromtimestamp(stats.st_mtime).strftime('%m/%d/%Y  %I:%M %p')

                if os.path.isdir(full_path):
                    text+= f"{mod_time}    <DIR>          {f}\n"
                    counter['dir_cnt'] += 1
                else:
                    counter['fil_cnt'] +=1
                    size = stats.st_size
                    counter['fil_size'] += size
                    text += f"{mod_time}         {size:>10} {f}\n"
            text += f"\n    {counter['fil_cnt']} File(s)         {counter['fil_size']:>10} bytes\n"
            text += f"    {counter['dir_cnt']} Dir(s)         {shutil.disk_usage(self.cwd).free:>10} bytes free\n\n"
            if args:
                if args == '/L':
                    return text.lower()
                elif args == '/B':
                    bare_view = "\n".join(os.listdir(path))
                    return bare_view
                else:
                    return 'argument is not good'
            else:
                return text
        except Exception as e:
            return(f"Error: {e}")

    def echo(self,args):
        args = ' '.join(args)

        if args == '.':
            return '\n'
        if '%' in args:
            try:
                result = self.replace_var(args)
                if result:
                    return (result)

            except Exception as err:
                return f'ERR: {err}'

        return args

    def replace_var(self, args):
        try:
            result = ''
            i = 0
            while i < len(args):
                if args[i] == '%':
                    end = args.find('%', i + 1)
                    if end == -1:
                        return None
                    var_name = args[i + 1:end]
                    var_value = os.environ.get(var_name.upper())

                    if var_value is not None:
                        result += var_value
                    else:
                        result += args[i:end + 1]
                    i = end + 1
                else:
                    result += args[i]
                    i += 1
            return result
        except Exception as err:
            print( f'ERRr: {err}')
            return None



    def type(self,filename):
        try:
            with open(filename,'r') as f:
                return f.read()

        except FileNotFoundError:
                return f"Error: The file '{filename}' was not found."
        except UnicodeDecodeError:
            return f"Error: The file '{filename}' is not a text file or has an unsupported encoding."
        except Exception as err:
            return f'ERR: {err}'


    def cls(self):
        print("\033c", end="")

    def open_file(self,filename,args=None):
        try:
            if DEBUG:
                print(f"Opening file: {filename}")
            filename = self.is_in_path(filename) or filename
            extension = '.' + filename.split('.')[1]
            if extension in self.extensions and extension != '.exe':
                app = self.extensions[extension]
                if extension == '.py':
                    subprocess.run([app,filename] +  (args if args else []))
                else:
                    subprocess.Popen([app, filename] +  (args if args else []))
            else:
                if DEBUG:
                    print('execute exe')
                subprocess.run([filename])

        except Exception as e:
            return f"ERR: {e}"


    def setW(self,args,var, value):
        try:


            if '/' in var:
                return 'not good parameter'

            if args:
                if '/' in args:
                    if '/A' in args:
                        try:
                            result = eval(value.strip())
                            if value:
                                os.environ[var.upper()] = str(result)
                                return f"{var}={result}"
                            else:
                                return str(result)
                        except Exception as e:
                            return f"ERR evaluating expression: {e}"
                    if '/P' in args:
                        value = input(value)
                else:
                    return 'not good parameter'
            if value:
                os.environ[var.upper()] = value
                text =  f"Set command for variable '{var}' is implemented."
            elif var:
                text =  f"{var}={os.environ.get(var.upper(), '')}"
            else:
                text = ''
                for k, v in os.environ.items():
                    text+= f"{k}={v}\n"

            return text
        except Exception as e:
            return f"Error: {e}"

    def ls(self,path="."):
        try:
            entries = os.listdir(path)
            for entry in entries:
                full_path = os.path.join(path, entry)
                stats = os.stat(full_path)
                size = stats.st_size
                mod_time = datetime.datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M')
                if os.path.isdir(full_path):
                    print(f"{mod_time:<20} <DIR>   {entry}")
                else:
                    print(f"{mod_time:<20} {size:>7} {entry}")
        except FileNotFoundError:
            print(f"ls: cannot access '{path}': No such file or directory")
        except PermissionError:
            print(f"ls: cannot open '{path}': Permission denied")

    def is_in_path(self, filename):
        try:
            if DEBUG:
                print(f"Checking if {filename} is in PATH")

            full_path = os.path.join(My_path, filename)
            if os.path.isfile(full_path):
                return full_path
            if os.path.isfile(full_path + ".exe"):
                return full_path + ".exe"

            paths = os.environ.get("PATH", "").split(os.pathsep)
            for path in paths:
                full_path = os.path.join(path, filename)
                if os.path.isfile(full_path):
                    return full_path
                if os.path.isfile(full_path + ".exe"):
                    return full_path + ".exe"

            return None
        except Exception as err:
            return f"ERR: {err}"


    def copy_file(self,src,dst):
        try:
            if os.path.exists(src):
                shutil.copy(src, dst)
            else:
                return "Source file doesnt exist"
        except Exception as e:
            return f"Error: {e}"

    def rename_file(self,src,dst):
        try:
            if os.path.exists(src):
                os.rename(src, dst)
            else:
                return "Source file doesnt exist"
        except Exception as e:
            return f"Error: {e}"

    def move_file(self,src,dst):
        try:
            if os.path.exists(src):
                shutil.move(src, dst)
            else:
                return "Source file doesnt exist"
        except Exception as e:
            return f"Error: {e}"

    def del_file(self,src):
        try:
            if os.path.exists(src):
                os.remove(src)
            else:
                return "Source file doesnt exist"
        except Exception as e:
            return f"Error: {e}"

    def mkdir(self,src):
        try:
            if not os.path.exists(src):
                os.mkdir(src)
            else:
                return "Source exist"
        except Exception as e:
            return f"Error: {e}"

    def rmdir(self,src):
        try:
            if os.path.exists(src):
                os.rmdir(src)
            else:
                return "Source doesnt exist"
        except Exception as e:
            return f"Error: {e}"