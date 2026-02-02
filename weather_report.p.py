import requests,json
from tkinter import*
from PIL import Image,ImageTk
from tkinter import messagebox

window=Tk()
window.configure(background='aqua')
window.geometry('1500x1500')

img=Image.open('climate.jpg')
img=ImageTk.PhotoImage(img)
i=Label(window,image=img)
i.place(x=1100,y=150)
i.image=img

city_name=StringVar()


    

def weather():
    messagebox.showinfo("LOADING...","PLEASE WAIT")
    global temperature,humidity,pressure,temp_min,temp_max,feels_like
    BASE_URL='https://api.openweathermap.org/data/2.5/weather?'
    URL=BASE_URL+'q='+city_name.get()+'&appid='+'d0b557d6b203ab716d24611e72c23487'
    response=requests.get(URL)
    data=response.json()
    main=data['main']
    print(main)
    temperature=main['temp']
    humidity=main['humidity']
    pressure=main['pressure']
    temp_min=main['temp_min']
    temp_max=main['temp_max']
   # feels_like=main['feels_like']
    print(temperature)
    
    window.destroy()
    inwindow=Tk()
    inwindow.configure(background='lightsteelblue')
    inwindow.geometry('1500x1500')
    
    img=Image.open('hum2.png')
    image_T=img.resize((500,500))
    img=ImageTk.PhotoImage(image_T)
    i=Label(inwindow,image=img)
    i.place(x=700,y=150)
    i.image=img
    
    Label(inwindow,text="WEATHER FORECAST",font=('elephant',30),fg='black').place(x=450,y=50)
    Label(inwindow,text="Temp_min",font=('Baskerville old face',30),fg='green').place(x=100,y=200)
    Label(inwindow,text=temp_min,font=('Baskerville old face',30),fg='blue').place(x=400,y=200)
    Label(inwindow,text="Temp_max",font=('Baskerville old face',30),fg='green').place(x=100,y=300)
    Label(inwindow,text=temp_max,font=('Baskerville old face',30),fg='blue').place(x=400,y=300)
    Label(inwindow,text="Total_Temp",font=('Baskerville old face',30),fg='green').place(x=100,y=400)
    Label(inwindow,text=temperature,font=('Baskerville old face',30),fg='blue').place(x=400,y=400)
    Label(inwindow,text="Humidity",font=('Baskerville old face',30),fg='green').place(x=100,y=500)
    Label(inwindow,text=humidity,font=('Baskerville old face',30),fg='blue').place(x=400,y=500)
    Label(inwindow,text="Pressure",font=('Baskerville old face',30),fg='green').place(x=100,y=600)
    Label(inwindow,text=pressure,font=('Baskerville old face',30),fg='blue').place(x=400,y=600)
    #Button(window,text='BACK',font=('Algerian',30),fg='green',command=back).place(x=470,y=500)
   # Label(inwindow,text="feels_like",font=('Baskerville old face',30),fg='green').place(x=100,y=700)
    #Label(inwindow,text=feels_like,font=('Baskerville old face',30),fg='blue').place(x=400,y=700)
#def back():
Label(window,text='WEATHER REPORT',font=('elephant',30),fg='red').place(x=430,y=200)  
Label(window,text='CITY NAME',font=('Baskerville old face',30),fg='orange').place(x=250,y=350)
Entry(window,text=city_name,font=('Baskerville old face',30),fg='blue').place(x=600,y=350)
Button(window,text='CHECK WEATHER',font=('Algerian',30),fg='green',command=weather).place(x=470,y=500)
#Label(window,text='Processing.....',font=('elephant',15),fg='crimson').place(x=400,y=600)
    

      


    
    
