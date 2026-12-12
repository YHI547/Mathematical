from calculator import Calculator
import mathematical_Operators
import Trigonometry
import geometry

from colorama import Fore, Style
import time
import sys
import subprocess
import os

def main():
    def clear():
        if os.name == "nt":
            subprocess.run("cls", shell=True)
        else:
            subprocess.run("clear", shell=True)


    clear()
        
    print(f"{Fore.GREEN}[0] Exit")
    print("[1] calculatore") 
    print("[2] mathematical Operators")
    print("[3] Geometry")
    print(f"[4] Trigonometry{Style.RESET_ALL}")

    try:
        choice = int(input("Enter number: "))
    except ValueError as e:
        print(f"Error : {e}")
        sys.exit(1)

    if choice == 0:
        def type(text="Ok Exit . . .", delay=0.09):
            for char in text:
                sys.stdout.write(char)
                sys.stdout.flush()
                time.sleep(delay)
            print()
        type()
        exit()


    elif choice == 1:
        try:
            a = float(input("Enter a: "))
            char = input("Enter char (+ - * / **) :")
            b = float(input("Enter b: "))
        
            clear()
            
            calculator = Calculator(a, b, char)
            result = calculator.calculate()
                
            print(result)
            
        except KeyboardInterrupt:
            print(f"\n[!] Closed")
            sys.exit(0)
        except ValueError as e:
            print(f"[!] Invalid input: {e}")
        except ZeroDivisionError as e:
            print(f"[!] Math error: ")    
            
    elif choice == 2 :
        clear()
        
        print(f"{Fore.GREEN}[1] Delta")
        print("[2] Factorial")
        print("[3] radical")
        print("[4] Percentage")
        print("[5] Even or Odd")
        print("[6] log")
        print(f"[7] Linear Equation{Style.RESET_ALL}")
        
        try:
            choice2 = int(input("Enter number :"))
        except ValueError:
            print("[!] Please enter a number")
            sys.exit(1)
        
        if choice2 == 1:
            try:
                a = float(input("Enter a: "))
                b = float(input("Enter b: "))
                c = float(input("Enter c: "))
            except ValueError as e:
                print(f"[!] Invalid input: {e}")
                sys.exit(1)

            
            clear()
            
            delta_a_b_c = mathematical_Operators.Delta(a, b, c)
            result_delta = delta_a_b_c.delta_x()
            print(result_delta)
        
        elif choice2 == 2:
            n = int(input("Enter n : "))
            
            clear()
            
            factoriall = mathematical_Operators.Factorial(n)
            result_factorial = factoriall.factor()
            print(result_factorial)

        elif choice2 == 3:
            clear()
            
            x = float(input("Enter x: "))
            
            radical = mathematical_Operators.Radical(x)
            result_radical = radical.radical()
            print(result_radical)
        
        elif choice2 == 4:
            clear()
            
            def explanation(text=":) => (x/y*100)", delay=0.09):
                for char in text:
                    sys.stdout.write(char)
                    sys.stdout.flush()
                    time.sleep(delay)
                print()
            explanation()
            
            x = float(input("Enter x: "))
            y = float(input("Enter y: "))
            
            percentage = mathematical_Operators.Percentage(x, y)
            result_percentage = percentage.percent()
            print(result_percentage)
        
        elif choice2 == 5:
            clear()
            
            n = int(input("Enter n: "))
            
            evenodd = mathematical_Operators.Evenodd(n)
            result_evenodd = evenodd.evenorodd()
            print(result_evenodd)
            
        elif choice2 == 6:
            clear()
            
            x = int(input("Enter x: "))
            z = int(input("Enter y: "))
            
            log = mathematical_Operators.Log(x, z)
            result_log = log.logs()
            print(result_log)
        
        elif choice2 == 7:
            
            clear()      
                
            a = int(input("Enter a: "))        
            b = int(input("Enter b: "))
            c = int(input("Enter c: "))
            
            linear_equation = mathematical_Operators.Linear_equation(a, b, c)
            result_lieq = linear_equation.lieq()
            print(result_lieq)
        else:
            print("[!] Invalid")

        
    elif choice == 3:
        
        clear()
        
        
        print(f"{Fore.GREEN}[1] Square")
        print("[2] Rectangle")
        print("[3] Tringle")
        print(f"[4] Circle{Style.RESET_ALL}")
        
        try:
            choice3 = int(input("Enter number: "))
        except ValueError:
            print("[!] Please enter a number")
            sys.exit(1)
        
        if choice3 == 1:
            
            clear()
            
            a = float(input("Enter a: "))
            
            square = geometry.Square(a)
            result_square_a_p = square.square_a_p()
            print(result_square_a_p)
        
        elif choice3 == 2:
            
            clear()
                
            
            l = float(input("Enter l: "))        
            w = float(input("Enter w: "))
            
            rectangle = geometry.Rectangle(l, w)
            result_rectangle = rectangle.rectangle()
            print(result_rectangle)
            
            
        elif choice3 == 3:
            
            clear()
                
            a = float(input("Enter a: "))
            b = float(input("Enter b: "))
            c = float(input("Enter c: "))
            
            triangle = geometry.Triangle(a, b, c)
            result_triangle = triangle.triangle()
            print(result_triangle)
        
        elif choice3 == 4:

            clear()
                
            r = float(input("Enter r: "))
            
            circle = geometry.Circle(r)
            result_circle = circle.circle()
            print(result_circle)
            
        else:
            print("[!] Invalid")
        
    elif choice == 4:

        
        
        clear()


        print(f"{Fore.GREEN}[1] Degree and Radian")
        print("[2] Sin Cos Tan Cot")
        print(f"[3] sctc{Style.RESET_ALL}")

        try:
            choice4 = int(input("Enter number: "))
        except ValueError:
            print("[!] Please enter a number")
            sys.exit(1)
        
        if choice4 == 1:
            
            clear()  
                
            x = float(input("Enter x: "))
            def type(text=f"{Fore.RED}if you want degrees to radians enter number (1)\n or radians to degree enter number (2) {Style.RESET_ALL}", delay=0.03):
                for char in text:
                    sys.stdout.write(char)
                    sys.stdout.flush()
                    time.sleep(delay)
                print()
            type()
            n = int(input("Enter 1 or 2: "))
            if n == 1 :
                
                degree = Trigonometry.Degree_radian(x)
                result_degree = degree.degree()
                print(result_degree)
            
            elif n == 2:
                radian = Trigonometry.Degree_radian(x)
                result_radian = radian.radian()
                print(result_radian)
                
            else:
                print("[!] Invalid")

        elif choice4 == 2:
            
            clear()
                
            name = input("Enter name(sin, cos, tan, cot) : ")
            x = float(input("Enter x: "))
            quadrant = int(input("Enter quadrant[1, 2, 3, 4]: "))
            
            sincoscottan = Trigonometry.Sincostancot(name, x, quadrant)
            result_scat = sincoscottan.scat()
            print(result_scat)
        
            
        elif choice4 == 3:

            clear()
            
            x = input("Enter name (sin , cos, tan, cot): ")
            
            sctc = Trigonometry.M(x)
            result_sctc = sctc.sctc()
            print(result_sctc)

if __name__ == "__main__":
    while True:
        try:
            main()
        except KeyboardInterrupt:
            print(f"\n[!] Closed")
            sys.exit(0)
        except ValueError as e:
            print(f"[!] Invalid input: {e}")
        except ZeroDivisionError as e:
            print(f"[!] Math error: {e}")
        except TypeError as e:
            print(f"[!] Type error: {e}")
        except Exception as e:
            print(f"[!] Unexpected error: {e}")
        try:
            print(f"{Fore.RED}[+] Returning to the main in 7 seconds . . .{Style.RESET_ALL}")
            print(f"{Fore.BLUE}[+] Please wait . . .{Style.RESET_ALL}")
            time.sleep(7)
        except KeyboardInterrupt:
            print(f"\n[!] Closed")
            sys.exit(0)
        except ValueError as e:
            print(f"[!] Invalid input: {e}")
        except ZeroDivisionError as e:
            print(f"[!] Math error: {e}")
        except TypeError as e:
            print(f"[!] Type error: {e}")
        except Exception as e:
            print(f"[!] Unexpected error: {e}")
