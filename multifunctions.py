class multifunctions():
    def subfields():
        sub=["Sub-fields in AI are:","Machine Learning","Neural Networks", "Vision","Robotics","Speech Processing", "Natural Language Processing" ]
        return sub

    def oddeven():
        age=int(input('enter ur age'))
        gender=input('enter ur gender')
        if(age>21 and gender=='male'):
            print('ur age is:', age,
                 'ur gender is:',gender,
                 'eligible')
        elif(age>18 and gender=='female'):
            print('ur age is:', age,
                 'ur gender is:',gender,
                 'eligible')
        else:
            print('ur age is', age,
                 'ur gender is:',gender,
                 'not eligible')
            return oddeven
    def percentage(s1,s2,s3,s4,s5):
        percent=((s1+s2+s3+s4+s5)/500)*100
        return percent

    def triangle(h,b):
        area=(h*b)/2
        return area
    def perimeter(h1,h2,b):
        per=h1+h2+b
        return per
     
