import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(-2.,2.,100)
y= (x**2)-(x**3)
plt.scatter(x, y, c=y, cmap='prism')
plt.xlabel('Ось х') 
plt.ylabel('Ось y')  
plt.grid(True )
plt.title('Горка') 
plt.show()

plt.pie([50,10,10,30], labels = ('Домашка', 'Перекус', 'Кофе-брейк', 'Пары'), autopct='%1.f%%')
plt.title('День студента')
plt.show()

x = ['Январь','Февраль','Март','Апрель','Май','Июнь','Июль','Август','Сентябрь','Октябрь','Ноябрь','Декабрь']
y= [-3.7, -2.3, -2.1, 6.9, 13.3, 14.5, 19.1, 16.3, 10.5, 2.4, -3.0, -6.9]
plt.bar(x, y, label='Средняя температура', alpha=0.7, color='lightblue') 
plt.plot(x, y, color='purple', marker='o', markersize=5)
plt.xlabel('Месяцы')
plt.ylabel('Температура (°C)')
plt.title('Среднемесячная температура')
plt.legend(loc='best')
plt.ylim(-7, 20)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
