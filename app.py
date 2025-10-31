from flask import Flask, render_template
import folium

app = Flask(__name__)

# Saudi Arabia regions data
REGIONS = [
    {"name": "الرياض", "capital": "الرياض", "info": "أكبر منطقة سكانًا هي قلب المملكة النابض، وعاصمتها السياسية والإدارية. تجمع بين الأصالة والحداثة، وتضم العديد من المعالم التاريخية مثل قصر المصمك.", "coords": [24.7136, 46.6753], "tuwaiq_school": {"boys": True, "girls": True}},
    {"name": "مكة المكرمة", "capital": "مكة المكرمة", "info": "   هي أقدس بقعة على وجه الأرض، وتضم الكعبة المشرفة والمسجد الحرام. هي قبلة المسلمين ووجهة الحجاج والمعتمرين من جميع أنحاء العالم، كما أنها مركز حضاري وتجاري هام .", "coords": [21.3891, 39.8579], "tuwaiq_school": {"boys": True, "girls": True}},
    {"name": "المدينة المنورة", "capital": "المدينة المنورة", "info": "تحتضن المسجد النبوي، وثاني أقدس الأماكن لدى المسلمين. تتميز بتاريخها العظيم المرتبط بالسيرة النبوية، وتعتبر وجهة دينية مهمة للسياحة..", "coords": [24.5247, 39.5692], "tuwaiq_school": {"boys": True, "girls": True}},
    {"name": "القصيم", "capital": "بريدة", "info": "تُعرف بكونها سلة غذاء المملكة، وتشتهر بزراعة التمور بأنواعها الفاخرة. هي منطقة زراعية غنية، وتتميز بطيبة أهلها وكرمهم.", "coords": [26.3590, 43.9819], "tuwaiq_school": {"boys": True, "girls": True}},
    {"name": "المنطقة الشرقية", "capital": "الدمام", "info": "هي مركز النفط والصناعة في المملكة، وتُطل على الخليج العربي. تضم أكبر حقول النفط في العالم، وتعتبر بوابة المملكة البحرية، وتشتهر بمدنها الساحلية الحيوية مثل الدمام والخبر.", "coords": [26.3927, 49.9777], "tuwaiq_school": {"boys": True, "girls": True}},
    {"name": "عسير", "capital": "أبها", "info": "تُعرف بجمال طبيعتها الخضراء وجبالها الشاهقة مثل جبال السودة. تُعتبر مصيفًا رئيسيًا في الصيف، وتشتهر بأجوائها المعتدلة وقراها التراثية.", "coords": [18.2164, 42.5053], "tuwaiq_school": {"boys": False, "girls": False}},
    {"name": "تبوك", "capital": "تبوك", "info": "تُعرف ببوابتها الشمالية، وتتميز بموقعها الاستراتيجي القريب من الأردن. هي منطقة زراعية مهمة وتشتهر بالورود والفواكه، وتضم مشاريع مستقبلية عملاقة مثل مشروع نيوم.", "coords": [28.3838, 36.5662], "tuwaiq_school": {"boys": False, "girls": False}},
    {"name": "حائل", "capital": "حائل", "info": "تُعرف بجبالها الرملية الخلابة، وتاريخها العريق الذي يجعلها عاصمة الكرم والطيب. تُعد نقطة وصل مهمة بين شمال المملكة ووسطها.", "coords": [27.5114, 41.7208], "tuwaiq_school": {"boys": False, "girls": False}},
    {"name": "الحدود الشمالية", "capital": "عرعر", "info": "هي واجهة المملكة الشمالية، وتشتهر بتراثها البدوي الأصيل وكونها ممرًا بريًا مهمًا للتجارة.", "coords": [30.9753, 41.0389], "tuwaiq_school": {"boys": False, "girls": False}},
    {"name": "جازان", "capital": "جيزان", "info": "تُعرف بطبيعتها الاستوائية المتنوعة، وتضم جزر فرسان التي تشتهر بشعابها المرجانية. هي سلة فاكهة المملكة، وتشتهر بمحاصيلها الزراعية المتنوعة مثل المانجو.", "coords": [16.8892, 42.5511], "tuwaiq_school": {"boys": False, "girls": False}},
    {"name": "نجران", "capital": "نجران", "info": "تتميز بطبيعتها الجبلية وتاريخها الغني الذي يمتد لآلاف السنين. هي واحة خضراء في قلب الصحراء، وتشتهر بعمارتها الطينية الفريدة.", "coords": [17.4933, 44.1277], "tuwaiq_school": {"boys": False, "girls": False}},
    {"name": "الباحة", "capital": "الباحة", "info": "تُلقب بحديقة الحجاز، وتشتهر بجمال طبيعتها الجبلية وغاباتها الكثيفة. تتميز بأجوائها الباردة صيفًا، وتضم العديد من القرى التراثية.", "coords": [20.0129, 41.4677], "tuwaiq_school": {"boys": False, "girls": False}},
    {"name": "الجوف", "capital": "سكاكا", "info": "هي واحة الشمال، وتشتهر بزراعة الزيتون والنخيل. تضم العديد من المواقع الأثرية مثل قلعة مارد، وتاريخها يعود إلى عصور قديمة.", "coords": [29.9697, 40.2064], "tuwaiq_school": {"boys": False, "girls": False}}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/regions-map')
def regions_map():
    # Create a map centered on Saudi Arabia
    m = folium.Map(
        location=[23.8859, 45.0792],
        zoom_start=5,
        tiles="CartoDB positron"
    )
    
    # Add markers for each region
    for region in REGIONS:
        # Build Tuwaiq school info
        tuwaiq_info = ""
        if region['tuwaiq_school']['boys'] or region['tuwaiq_school']['girls']:
            tuwaiq_info = "<p><strong>ثانوية الموهوبين التقنية:</strong></p><ul style='margin: 5px 0; padding-right: 20px;'>"
            if region['tuwaiq_school']['boys']:
                tuwaiq_info += "<li>بنين ✓</li>"
            if region['tuwaiq_school']['girls']:
                tuwaiq_info += "<li>بنات ✓</li>"
            tuwaiq_info += "</ul>"
        else:
            tuwaiq_info = "<p><strong>ثانوية الموهوبين التقنية:</strong> غير متوفرة</p>"
        
        # Create HTML content for popup
        popup_html = f"""
        <div dir="rtl" style="font-family: 'Tajawal', sans-serif; padding: 15px; min-width: 250px;">
            <h3 style="color: #5DADE2; margin-bottom: 15px; text-align: center;">{region['name']}</h3>
            <div style="background: #F8FBFF; padding: 10px; border-radius: 8px; margin-bottom: 10px;">
                <p style="margin: 5px 0;"><strong>العاصمة:</strong> {region['capital']}</p>
                <p style="margin: 5px 0;"><strong>معلومات:</strong> {region['info']}</p>
            </div>
            <div style="background: #EBF4FF; padding: 10px; border-radius: 8px;">
                {tuwaiq_info}
            </div>
        </div>
        """
        
        # Choose marker color based on Tuwaiq school availability
        marker_color = 'blue' if (region['tuwaiq_school']['boys'] or region['tuwaiq_school']['girls']) else 'gray'
        
        # Add marker with tooltip and popup
        folium.Marker(
            location=region['coords'],
            tooltip=f"{region['name']} — {region['capital']}",
            popup=folium.Popup(popup_html, max_width=350),
            icon=folium.Icon(color=marker_color)
        ).add_to(m)
    
    # Return the map as HTML
    return render_template('map.html', folium_map=m._repr_html_())

if __name__ == '__main__':
    app.run(debug=True)