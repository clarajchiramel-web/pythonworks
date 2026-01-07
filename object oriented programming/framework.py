class FrameWork:
    name:str
    language:str
    architecture:str

    def set_framework(self,name,language,architecture):
        self.name=name
        self.language=language
        self.architecture=architecture

    def display(self):
        print(self.name,self.language,self.architecture)

frame_instance1=FrameWork()
frame_istance2=FrameWork()

frame_instance1.set_framework("datascience","python","mvt")
frame_istance2.set_framework("django","python","mvt")

frame_instance1.display()
frame_istance2.display()