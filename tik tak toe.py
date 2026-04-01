from tkinter import *
root = Tk()
#game is going parallel to buttons 
# for proper game add 400 to the x axis of button while creating cross or circle
lst_diagonal = []
lst_x_axis_1 = []
lst_x_axis_2 = []
lst_x_axis_3 = []
lst_y_axis_1 = []
lst_y_axis_2 = []
lst_y_axis_3 = []


canvas = Canvas(root, bg="white",height=700, width=700)
canvas.create_line(490,20,490,180,fill="black", width=2  )
canvas.create_line(490+60,20,490+60,180,fill="black", width=2  )

canvas.create_line(420,70,620,70,fill="black",width=2)
canvas.create_line(420,130,620,130,fill="black",width=2)
def draw_cross_1():
    canvas.create_text(460,40,text="❌")
    lst_x_axis_1.append(1)
    lst_y_axis_1.append(1)
    lst_diagonal.append(1)
    if sum(lst_diagonal) == 3:
            canvas.create_text(350,310,text="crosss won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_x_axis_1) == 3:
           canvas.create_text(350,310,text="crosss won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_y_axis_1) == 3:
           canvas.create_text(350,310,text="crosss won",font=("Arial", 18, "bold"),fill="black")
        
    print(lst_diagonal)

def draw_cross_2():
     canvas.create_text(520,40,text="❌")
     lst_x_axis_1.append(1)
     lst_y_axis_2.append(1)
     if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_1) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_2) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")     
def draw_cross_3():
     canvas.create_text(580,40,text="❌")
     lst_x_axis_1.append(1)
     lst_y_axis_3.append(1)
     lst_diagonal.append(1)
     
     if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_1) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_3) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")     

def draw_cross_4():
     lst_y_axis_1.append(1)
     lst_x_axis_2.append(1)   
     if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_2) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_1) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     canvas.create_text(460,100,text="❌")
    
    
    
def draw_cross_5():
     canvas.create_text(520,100,text="❌")
     lst_x_axis_2.append(1)
     lst_y_axis_2.append(1)
     lst_diagonal.append(1)
     if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_2) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_2) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     print(lst_diagonal)
def draw_cross_6():
      canvas.create_text(580,100,text="❌")
      lst_x_axis_2.append(1)
      lst_y_axis_3.append(1)
      if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_x_axis_2) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_y_axis_3) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
def draw_cross_7():
    canvas.create_text(460,160,text="❌")
    lst_x_axis_3.append(1)
    lst_y_axis_1.append(1)
    if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_x_axis_3) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_y_axis_1) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
    lst_diagonal.append(1)
def draw_cross_8():
     canvas.create_text(520,160,text="❌")
     lst_x_axis_3.append(1)
     lst_y_axis_2.append(1)
     if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_3) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_2) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
def draw_cross_9():
      canvas.create_text(580,160,text="❌")
      lst_x_axis_3.append(1)
      lst_y_axis_3.append(1)
      lst_diagonal.append(1)
      print(lst_diagonal)
      if sum(lst_diagonal) == 3:
            canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_x_axis_3) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_y_axis_3) == 3:
           canvas.create_text(350,350,text="crosss won",font=("Arial", 18, "bold"),fill="black")
           

def draw_circle_1():
    canvas.create_text(460,40,text="⭕")
    lst_x_axis_1.append(3)
    lst_y_axis_1.append(3)
    lst_diagonal.append(3)
    if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_x_axis_1) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_y_axis_1) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
def draw_circle_2():
     canvas.create_text(520,40,text="⭕")
     lst_x_axis_1.append(3)
     lst_y_axis_2.append(3)
     if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_1) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_2) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")    
def draw_circle_3():
    canvas.create_text(580,40,text="⭕")
    lst_x_axis_1.append(3)
    lst_y_axis_3.append(3)
    lst_diagonal.append(3)
    if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_x_axis_1) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
    if sum(lst_y_axis_3) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")     
def draw_circle_4():
     canvas.create_text(460,100,text="⭕")

     lst_x_axis_2.append(3)
     lst_y_axis_1.append(3)
     if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_2) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_1) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
def draw_circle_5():
      canvas.create_text(520,100,text="⭕")
      lst_x_axis_2.append(3)
      lst_y_axis_2.append(3)
      if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_x_axis_2) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_y_axis_2) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")

def draw_circle_6():
     canvas.create_text(580,100,text="⭕")
     lst_x_axis_2.append(3)
     lst_y_axis_3.append(3)
     if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_2) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_3) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black") 
def draw_circle_7():
     canvas.create_text(460,160,text="⭕")
     lst_x_axis_3.append(3)
     lst_y_axis_1.append(3)
     if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_3) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_1) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
def draw_circle_8():
      canvas.create_text(520,160,text="⭕")
      lst_x_axis_3.append(3)
      lst_y_axis_2.append(3)
      if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_x_axis_3) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
      if sum(lst_y_axis_2) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
def draw_circle_9():
     canvas.create_text(580,160,text="⭕")
     lst_x_axis_3.append(3)
     lst_y_axis_3.append(3)
     if sum(lst_diagonal) == 9:
            canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_x_axis_3) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")
     if sum(lst_y_axis_3) == 9:
           canvas.create_text(350,350,text="circle won",font=("Arial", 18, "bold"),fill="black")      
     
     
     

button_1 = Button(root, text="draw cross 1",command=draw_cross_1).place(x=60,y=40)
button_2 = Button(root, text="draw cross 2",command=draw_cross_2).place(x=140,y=40) 
button_3 = Button(root, text="draw cross 3",command=draw_cross_3).place(x=220,y=40)
button_4 = Button(root, text="draw cross 4",command=draw_cross_4).place(x=60,y=80)
button_5 = Button(root, text="draw cross 5",command=draw_cross_5).place(x=140,y=80)
button_6 = Button(root, text="draw cross 6",command=draw_cross_6).place(x=220,y=80)
button_7 = Button(root, text="draw cross 7",command=draw_cross_7).place(x=60,y=120)
button_8 = Button(root, text="draw cross 8",command=draw_cross_8).place(x=140,y=120)
button_9 = Button(root, text="draw cross 9",command=draw_cross_9).place(x=220,y=120)


button_1q = Button(root, text="draw circle 1",command=draw_circle_1).place(x=60 ,y=40+ 300 )
button_2w = Button(root, text="draw circle 2",command=draw_circle_2).place(x=140,y=40+ 300 ) 
button_3e = Button(root, text="draw circle 3",command=draw_circle_3).place(x=220,y=40+ 300 )
button_4r = Button(root, text="draw circle 4",command=draw_circle_4).place(x=60 ,y=80+ 300 )
button_5t = Button(root, text="draw circle 5",command=draw_circle_5).place(x=140,y=80+ 300 )
button_6y = Button(root, text="draw circle 6",command=draw_circle_6).place(x=220,y=80+ 300 )
button_7u = Button(root, text="draw circle 7",command=draw_circle_7).place(x=60 ,y=120+300)
button_8i = Button(root, text="draw circle 8",command=draw_circle_8).place(x=140,y=120+300)
button_9o = Button(root, text="draw circle 9",command=draw_circle_9).place(x=220,y=120+300)
canvas.pack()
root.mainloop()
       
   



