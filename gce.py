import turtle
import math

def get_optimal_polygon(value):
    """1. حساب وتحديد المضلع الأنسب وحجمه بناءً على القيمة"""
    if value == 0:
        return 3, "مثلث (Triangle)"
    
    # حساب عدد الأضلاع المطلوبة بناءً على السعة 2^N - 1
    required_sides = math.ceil(math.log2(value + 1))
    # الحد الأدنى للهندسة في النظام هو المثلث (3 أضلاع)
    n = max(3, required_sides)
    
    polygon_names = {
        3: "مثلث (Triangle)", 4: "مربع (Square)", 
        5: "مخمس (Pentagon)", 6: "مسدس (Hexagon)",
        7: "مسبع (Heptagon)", 8: "مثمن (Octagon)"
    }
    name = polygon_names.get(n, f"مضلع ذو {n} ضلعاً")
    return n, name

def get_activated_edges(value, total_sides):
    """تحويل الرقم إلى مصفوفة البتات الثنائية لتحديد الأضلاع المفعّلة"""
    activated = []
    temp = int(value)
    for k in range(total_sides):
        if (temp >> k) & 1:
            activated.append(k)
    return activated

def draw_single_polygon(t, total_sides, activated_edges, side_length):
    """دالة فرعية لرسم مضلع واحد مع عقارب الساعة بناءً على أضلاعه المفعلة"""
    external_angle = 360 / total_sides
    for k in range(total_sides):
        if k in activated_edges:
            t.pencolor("red")
            t.pensize(6)
        else:
            t.pencolor("black")
            t.pensize(2)
            
        t.forward(side_length)
        t.right(external_angle)

def draw_complete_gec(int_val, frac_val, full_string):
    """2. رسم العدد العشري كاملاً طبقاً لقواعد الاختراع (مضلع | مضلع)"""
    # حساب الأشكال للأجزاء
    int_sides, int_name = get_optimal_polygon(int_val)
    int_activated = get_activated_edges(int_val, int_sides)
    
    frac_sides, frac_name = get_optimal_polygon(frac_val)
    frac_activated = get_activated_edges(frac_val, frac_sides)
    
    # إعداد شاشة الرسم والقلم
    screen = turtle.Screen()
    screen.setup(800, 500)
    screen.title("الترميز الهندسي للثوابت (GEC) - aospro")
    
    t = turtle.Turtle()
    t.speed(4)
    
    # كتابة النصوص التوضيحية في الأعلى
    t.penup()
    t.goto(-350, 180)
    t.write(f"العدد المدخل: {full_string}", font=("Arial", 16, "bold"))
    t.goto(-350, 150)
    t.write(f"الجزء الصحيح [{int_val}]: {int_name} | الأضلاع: {int_activated}", font=("Arial", 11, "normal"))
    t.goto(-350, 120)
    t.write(f"الجزء العشري [{frac_val}]: {frac_name} | الأضلاع: {frac_activated}", font=("Arial", 11, "normal"))
    
    side_len = 100
    
    # ---- الخطوة أ: رسم المضلع الأول (الجزء الصحيح) ----
    t.goto(-250, -50) # نقطة البداية للمضلع الأول
    t.pendown()
    draw_single_polygon(t, int_sides, int_activated, side_len)
    
    # ---- الخطوة ب: رسم الفاصلة العمودية | ----
    t.penup()
    # الانتقال إلى مسافة متوسطة بين المضلعين
    t.goto(0, -120) 
    t.setheading(90) # توجيه السهم للأعلى لرسم الخط القائم
    t.pendown()
    t.pencolor("blue") # تلوين الفاصلة باللون الأزرق لتمييزها
    t.pensize(4)
    t.forward(140)
    
    # إعادة توجيه السهم للوضع الافتراضي (اليمين)
    t.penup()
    t.setheading(0) 
    
    # ---- الخطوة ج: رسم المضلع الثاني (الجزء العشري) ----
    t.goto(150, -50) # نقطة البداية للمضلع الثاني
    t.pendown()
    draw_single_polygon(t, frac_sides, frac_activated, side_len)
    
    t.hideturtle()
    print("\nاكتمل رسم الثابت بنجاح! أغلق النافذة للخروج.")
    screen.mainloop()

# --- محرك البرنامج الرئيسي ---
if __name__ == "__main__":
    print("="*50)
    print("  برنامج الترميز الهندسي للثوابت المطور (GEC)")
    print("="*50)
    
    user_input = input("الرجاء إدخال الثابت المراد رسمه (مثال 2.7 أو 3.14): ")
    
    if '.' in user_input:
        parts = user_input.split('.')
        integer_part = int(parts[0])
        # نأخذ الجزء العشري كعدد صحيح لتشطيره (مثال: .14 تصبح 14)
        fractional_part = int(parts[1]) if parts[1] else 0
    else:
        integer_part = int(user_input)
        fractional_part = 0
        
    draw_complete_gec(integer_part, fractional_part, user_input)
