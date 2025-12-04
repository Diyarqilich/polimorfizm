#N1
# class Hayvon :
#     def __init__(self,nomi,harakati):
#         self.nomi=nomi
#         self.harakati=harakati
#     def animal(self) :
#         return f'{self.nomi} hayvoni va harakati {self.harakati}'
# dog1=Hayvon('eshak','yugurish')
# print(dog1.animal())

# class Baliq(Hayvon) :
#     def __init__(self, nomi, harakati):
#         super().__init__(nomi, harakati)
#     def animal(self):
#         return super().animal()
# cat1=Baliq('baliq','suzish')
# print(cat1.animal())

# class Qush(Hayvon) :
#     def __init__(self, nomi, harakati):
#         super().__init__(nomi, harakati)
#     def animal(self):
#         return super().animal()
# mouse1=Qush('qush','uchish')
# print(mouse1.animal())
#N2
# class Texnika :
#     def __init__(self,nomi,kompaniya):
#         self.nomi=nomi
#         self.kompaniya=kompaniya
#     def gadjet(self) :
#         return f'telefoni nomi {self.nomi} va kompaniyasi {self.kompaniya}'
# nokia=Texnika('nokia 3310','nokia')
# print(nokia.gadjet())

# class Telefon(Texnika):
#     def __init__(self, nomi, kompaniya):
#         super().__init__(nomi, kompaniya)
#     def gadjet(self):
#         return super().gadjet()
# phone=Telefon('iphone','apple')
# print(phone.gadjet())

# class Kompyuter(Texnika):
#     def __init__(self, nomi, kompaniya):
#         super().__init__(nomi, kompaniya)
#     def gadjet(self):
#         return super().gadjet()
# pk=Kompyuter('makbook','apple')
# print(pk.gadjet())
#N3
# class Oquvchi:
#     def __init__(self,ismi,maktabi):
#         self.ismi=ismi
#         self.maktabi=maktabi
#     def sinf(self):
#         return f'ism: {self.ismi} va maktabini nomi {self.maktabi}'
# mit=Oquvchi('diyar',34)
# print(mit.sinf())

# class Talaba(Oquvchi):
#     def __init__(self, ismi, maktabi):
#         super().__init__(ismi, maktabi)
#     def sinf(self):
#         return super().sinf()
# n1=Talaba('sardor',12)
# print(n1.sinf())

# class Maktab(Oquvchi):
#     def __init__(self, ismi, maktabi):
#         super().__init__(ismi, maktabi)
#     def sinf(self):
#         return super().sinf()
# mk1=Maktab('elbek',99)
# print(mk1.sinf())
#N4
class Meva :
    def __init__(self,nom,tam):
        self.nom=nom
        self.tam=tam
    def fruct(self):
        return f'mevani nomi {self.nom} va tami {self.tam}'
ananas=Meva('olma','shirin')
print(ananas.fruct())

# class Olma(Meva):
#     def __init__(self, nom, tam):
#         super().__init__(nom, tam)
#     def fruct(self):
#         return super().fruct()
# vananas=Olma('qalampr','otchq')
# print(vananas.fruct())

# class Banan(Meva):
#     def __init__(self, nom, tam):
#         super().__init__(nom, tam)
#     def fruct(self):
#         return super().fruct()
# sok=Banan('limon','nordon')
# print(sok.fruct())
#N5
# class Tushntirish(Meva):
#     def __init__(self, nom='tarvuz', tam='bemaza'):
#         super().__init__(nom, tam)
#     def fruct(self):
#         return super().fruct()
# ol=Tushntirish()
# print(ol.fruct())
        
