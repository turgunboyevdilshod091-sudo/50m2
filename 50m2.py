#1
# def yigindi(son1:int,son2:int,son3:int):
#     return son1+son2+son3
# print(yigindi(5,7,8))
#2
# def katta_harf(matn:str):
#     return matn.upper()
# print(katta_harf("2017 Real madrid best prime"))
#3
# def kvadrat(son:int):
#     return son**2
# print(kvadrat(12))
# 4
# def salom(ism:str):
#     return f"salom {ism}"
# print(salom("Dilshod"))
#5
# def ortachasi(son1:int,son2:int)->float:
#     return son1+son2/2
# print(ortachasi(5,48))
#6
# def eng_kattasi(list1:list):
#     katta=0
#     for i in list1:
#         if i>katta:
#             katta=i
#     return katta
# print(eng_kattasi(list(1,4,7,8,9,5,6,45,75,78,95)))
#7
# def uzunlik(soz:str):
#     return len(soz)
# print(uzunlik("Captain America"))
#8
# def kopaytma(*args):
#     k=1
#     for i in args:
#         k=k*i
#     return k
# print(kopaytma(1,4,7,2,5,8,6,1,2,5))
#9
# def malumot(**kwargs):
#     return f"Ismi {kwargs["ism"]}, familyasi {kwargs["familya"]} yoshi {kwargs["yosh"]}"
# print(malumot(ism="Dilshod",familya="Turgunboyev",yosh=17))
#10
# def juft_toq(son:int):
#     if son%2==0:
#         return "Juft son"
#     else: return "Toq son"
# print(juft_toq(15))
#11
# def eng_kichigi(son1:int,son2:int,son3:int):
#     return min(son1,son2,son3)
# print(eng_kichigi(5,7,9))
#12
# def soni(matn:str)->int:
#     return len(matn.split(" "))
# print(soni("salom men sen u"))
#13
# def q(*args):
#     n="  "
#     for i in args:
#         n=n+i
#     return n
# print(q("salom ","dunyo"))
# #14
# def talaba(**kwargs):
#     for fan in kwargs.keys():
#         if kwargs["Algebra"]!=5 and kwargs["geometriya"]!=4:
#             continue
#         else:
#             print(f"{fan} bahosi: {kwargs["Algebra"]}")
#             print(f"{fan} bahosi: {kwargs["geometriya"]}")
            
# talaba(Algebra=5,geometriya=4)
#15
# def ortachasi(*args):
#     n=0
#     for i in args:
#         n=n+i
#     return n/len(args)
# print(ortachasi(15,78,9,5,4,3,5,4))
#16
# def faktorial(son1):
#     n=1
#     for i in range(1,son1+1):
#         n=n*i
#     return n
# print(faktorial(3))
#17
# def reverse1(string:str):
#     return string[::-1]
# print(reverse1("dilshod"))
#18
# def eng_kattasi(*args):
#     katta=0
#     for i in args:
#         if i>katta:
#             katta=i
#     return katta
# print(eng_kattasi(14,78,45,5,1,6,5,5,5,))
#19
# def ytr(**kwargs):
#     return kwargs.keys()
# print(ytr(salom="str",man="san"))
#20
# def yigindi(son1):
#     n=0
#     for i in range(1,son1):
#         n=n+i
#     return n
# print(yigindi(78))
#21
# def juft(list1:list):
#     list2=[]
#     for i in list1:
#         if i%2==0:
#             list2.append(i)
#     return list2
# print(juft(list(range(1,6))))
#22
# def uzunlik(*args):
#     sorted(args,key=lambda x:len(x))
#     return args[-1]
# print(uzunlik("salom","hshdf","jsdhusd"))
#23
# def summa(**kwargs):
#     narx=0
#     for i in kwargs.values():
#         narx=narx+i
#     return narx
# print(summa(non=14,gosht=78))
#24

#25
# def qoshish(*args):
#     j=0
#     for i in args:
#         j=j+i
#         def kvadrat(j):
#             kvadrat(args)
#     return j**2
# print(qoshish(5,5))
#26
# def matn(m:str):
#     def katta(n):
#         m(n)
#     return m.upper()
# print(matn("salom"))
#27
# def ortacha(*args):
#     n=0
#     for i in args:
#         n=n+i
#     return n/len(args)
# print(ortacha(1,7,8,6,2,7,2,7))
#28
# def musbat(list1:list):
#     yangi=[]
#     for i in list1:
#         if i>=0:
#             yangi.append(i)
#     return yangi
# print(musbat(list([1,-7,-8,4,7,5])))
#29
# def unli_harf(matn:str):
#     unli=0
#     for n in "aouie":
#         s=matn.count(n)
#         unli=unli+s
#     return unli
# print(unli_harf("salom"))
#30
# def malumot(**kwargs):
#     return f"Ismim {kwargs["ism"]}, yoshim {kwargs["yosh"]}, Men {kwargs["shahar"]}da yashayman."
# print(malumot(ism="Dilshod",yosh=17,shahar="Madrid"))
#31
# def tub(son1:int):
#     if son1<=1:
#         print( "Tub son emas")
#     else:
#         for i in range(2,son1,1):
#             if son1%i==0:
#                 print("Tub son emas")
#                 break
#             else:
#                 continue
#         else:
#            print("Tub son")
# tub(13)
#32
# def tartiblash(*args):
#     return sorted(args)
# print(tartiblash(15,78,45,0,1))
#33
# def matn(matn1:str):
#     def bolish(spl):
#         matn1(spl)
#     return matn1.split()
# print(matn("salom men sen"))
#34
# def ortacha_baho(**kwargs):
#     n=0
#     for i in kwargs.values():
#         n=n+i
#     return n/len(kwargs)
# print(ortacha_baho(matematika=5,ona_tili=4,adabiyod=5))
#35

#36

#39
# def eng_qimmat(**kwargs):
#     return max(kwargs.values())
# print(eng_qimmat(gosht=15,non=3))
#40

#41
# def palindrom(*args):
#     n=[]
#     for i in args:
#         if i==i[::-1]:
#             n.append(i)
#         else:
#             continue
#     return f"{n} palindrom"
# print(palindrom("salom","non","son"))
#42
# def matn(soz:str):
#     soz.lower()
#     def birinchi_harf(harf):
#         soz(harf)
#     return soz.capitalize()
# print(matn("salom"))
#43
# def filtr(list1:list):
#     musbat=[]
#     nol=[]
#     manfiy=[]
#     for i in list1:
#         if i==0:
#             nol.append(i)
#         elif i>0:
#             musbat.append(i)
#         else:
#             manfiy.append(i)
#     return f" musbat sonlar: {musbat},manfiy sonlar: {manfiy} va nol:{nol}"
# print(filtr(list([1,-7,0,2,5,-8,-45,-12,45,0])))
#44
# def kopaytma(**kwargs):
#     n=1
#     for i in kwargs.values():
#         n=n*i
#     return n
# print(kopaytma(son1=5,son2=87,son3=2))
#45
        
#46
# sonlar=[1,1,4,5,7,4,8,9,6,3,2,1]
# tartiblash=sorted(sonlar,key=lambda x:sonlar.count(x),reverse=True)
# print(tartiblash)
#47
# def tartib(*args):
#     return sorted(args)
# print(tartib("salom","men","a"))
#48

#49
# def k(son1:int):
#     def kvadrat(son2:int):
#         son1(son2)
#     return son1**2
# print(k(4)) 
#50

