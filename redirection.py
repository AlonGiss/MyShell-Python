import subprocess,os,shutil



class Redirection:
    def __init__(self):
        pass


    def red_in(self,text,filename,option):
        try:
            if option == '>':
                c = 'w'
            else:
                c = 'a'
            with open(filename,c,encoding="utf-8") as f:
                f.write(text)
        except Exception as err:
            print('Cant do it')

    def red_out(self,filename):
        try:
            with open(filename,'r',encoding="utf-8") as f:
                return f.read()

        except Exception as err:
            print('Cant do it')

