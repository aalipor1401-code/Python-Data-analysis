from graphviz import Digraph

# ایجاد یک گراف جهت‌دار جدید
dot = Digraph(comment='درخت ارتباطی تجارت الکترونیک به پیش‌بینی قیمت', strict=True)
dot.attr(rankdir='TB', splines='spline', nodesep='0.8', ranksep='1.2', overlap='false')
dot.attr(fontname="Tahoma", fontsize="11")

# تعریف استایل‌های عمومی برای نودها و لبه‌ها
dot.attr('node', shape='box', style='rounded,filled', fontname="Tahoma", fontsize="10", margin="0.1")
dot.attr('edge', fontname="Tahoma", fontsize="8", arrowsize="0.7")

# پالت رنگی پیشنهادی
L1_COLOR = '#E8F5E9'
L1_NODE_FILL = '#C8E6C9'
L1_NODE_BORDER = '#A5D6A7'
START_NODE_FILL = '#A6E3A1'

L2_COLOR = '#E3F2FD'
L2_NODE_FILL = '#BBDEFB'
L2_NODE_BORDER = '#90CAF9'

L3_COLOR = '#FFFDE7'
L3_NODE_FILL = '#FFF59D'
L3_NODE_BORDER = '#FFEE58'

L4_COLOR = '#F3E5F5'
L4_NODE_FILL = '#E1BEE7'
L4_NODE_BORDER = '#CE93D8'
END_NODE_FILL = '#F38BA8'

# استایل‌های خاص برای نودهای شروع و پایان (fontweight='bold' برای پررنگ کردن)
start_node_attrs = {'fillcolor': START_NODE_FILL, 'color': '#74A878', 'fontcolor': 'black', 'fontweight': 'bold'}
end_node_attrs = {'fillcolor': END_NODE_FILL, 'color': '#C05F7F', 'fontcolor': 'black', 'fontweight': 'bold'}

# استایل‌های خاص برای انواع لبه‌ها
is_a_edge_attrs = {'label': 'از جنس (is-a)', 'color': '#0277BD', 'style': 'dashed', 'fontcolor': '#0277BD', 'fontsize':'7'}
has_a_edge_attrs = {'label': 'شامل (has-a)', 'color': '#388E3C', 'style': 'solid', 'fontcolor': '#388E3C', 'fontsize':'7'}
flow_edge_attrs = {'color': '#555555', 'fontsize':'7'}


# لایه ۱: مفهوم کلان تجارت الکترونیک و اجزای اصلی
with dot.subgraph(name='cluster_layer1') as l1:
    l1.attr(label='لایه ۱: مفهوم کلان تجارت الکترونیک و اجزای اصلی', style='filled,rounded', color=L1_NODE_BORDER, fillcolor=L1_COLOR, fontname="Tahoma", fontsize="12")
    # حذف تگ‌های <b> از اینجا
    l1.node('A', 'تجارت الکترونیک\n(شروع)', **start_node_attrs)
    l1.node('B', 'اکوسیستم داده و فرآیندهای مرتبط', fillcolor=L1_NODE_FILL, color=L1_NODE_BORDER)
    dot.edge('A', 'B', **{**has_a_edge_attrs, 'label': 'شامل (has-a)\nاکوسیستم'})

# لایه ۲: ساختار داده‌ها و تحلیل‌های بنیادین
with dot.subgraph(name='cluster_layer2') as l2:
    l2.attr(label='لایه ۲: ساختار داده‌ها و تحلیل‌های بنیادین', style='filled,rounded', color=L2_NODE_BORDER, fillcolor=L2_COLOR, fontname="Tahoma", fontsize="12")
    l2.node('C', 'داده‌های بزرگ تجاری (Big Data)', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)
    l2.node('C1', 'الف) داده‌های رفتار مشتری\n(الگوهای کلیک، سابقه خرید، نظرات)', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)
    l2.node('C2', 'ب) داده‌های روندهای بازار\n(قیمت‌های تاریخی، حجم معاملات فصلی، شاخص‌های اقتصادی)', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)
    l2.node('C3', 'ج) داده‌های عملیاتی و فروش\n(سطوح موجودی، داده‌های لجستیک، اطلاعات تراکنش)', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)
    l2.node('D', 'فرآیندهای تحلیل داده', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)
    l2.node('D1', 'پردازش و آماده‌سازی داده‌ها\n(پاک‌سازی، تبدیل، یکپارچه‌سازی)', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)
    l2.node('D_ProcessedData', 'داده‌های پاک‌شده و ساختاریافته', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)
    l2.node('D2', 'تحلیل‌های توصیفی و اکتشافی\n(برای درک اولیه داده‌ها و شناسایی الگوها)', fillcolor=L2_NODE_FILL, color=L2_NODE_BORDER)

    dot.edge('B', 'C', **{**has_a_edge_attrs, 'label': 'شامل (has-a)\nداده‌های بزرگ'})
    dot.edge('C', 'C1', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('C', 'C2', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('C', 'C3', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('B', 'D', **{**has_a_edge_attrs, 'label': 'شامل (has-a)\nفرآیندهای تحلیل'})
    dot.edge('D', 'D1', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('D1', 'D_ProcessedData', label='منجر به', **flow_edge_attrs)
    dot.edge('D_ProcessedData', 'C1', label='ورودی برای تحلیل', style='dotted', **flow_edge_attrs)
    dot.edge('D_ProcessedData', 'C2', label='ورودی برای تحلیل', style='dotted', **flow_edge_attrs)
    dot.edge('D', 'D2', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('C1', 'D2', label='داده‌های ورودی', **flow_edge_attrs)
    dot.edge('C2', 'D2', label='داده‌های ورودی', **flow_edge_attrs)
    dot.edge('C3', 'D2', label='داده‌های ورودی', **flow_edge_attrs)

# لایه ۳: هوشمندی مصنوعی و مدل‌سازی پیشرفته
with dot.subgraph(name='cluster_layer3') as l3:
    l3.attr(label='لایه ۳: هوشمندی مصنوعی و مدل‌سازی پیشرفته', style='filled,rounded', color=L3_NODE_BORDER, fillcolor=L3_COLOR, fontname="Tahoma", fontsize="12")
    l3.node('E', 'مجموعه تکنیک‌های هوشمندسازی و مدل‌سازی', fillcolor=L3_NODE_FILL, color=L3_NODE_BORDER)
    l3.node('E_AI', 'بخش هوش مصنوعی (AI)', fillcolor=L3_NODE_FILL, color=L3_NODE_BORDER)
    l3.node('ML', 'زیرمجموعه یادگیری ماشین (ML)', fillcolor=L3_NODE_FILL, color=L3_NODE_BORDER)
    l3.node('Algo', 'انواع الگوریتم‌های یادگیری ماشین بهینه‌سازی شده\n(رگرسیون، طبقه‌بندی، سری زمانی، شبکه‌های عصبی)', fillcolor=L3_NODE_FILL, color=L3_NODE_BORDER)
    l3.node('Algo_Type', 'الگوریتم پیش‌بینی (مفهوم کلی)', shape='ellipse', fillcolor=L3_NODE_FILL, color=L3_NODE_BORDER)
    l3.node('Models', 'مدل‌های پیش‌بینی آموزش‌دیده و اعتبارسنجی‌شده', fillcolor=L3_NODE_FILL, color=L3_NODE_BORDER)

    dot.edge('B', 'E', **{**has_a_edge_attrs, 'label': 'شامل (has-a)\nتکنیک‌های هوشمندسازی'})
    dot.edge('E', 'E_AI', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('E_AI', 'ML', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('ML', 'Algo', **{**has_a_edge_attrs, 'label': 'شامل (has-a)'})
    dot.edge('Algo', 'Algo_Type', **{**is_a_edge_attrs, 'constraint':'false'})
    dot.edge('C1', 'Algo', label='داده‌های مشتری برای آموزش', **flow_edge_attrs)
    dot.edge('C2', 'Algo', label='داده‌های بازار برای آموزش', **flow_edge_attrs)
    dot.edge('D2', 'Algo', label='نتایج تحلیل‌های اولیه به عنوان ورودی/راهنما', **flow_edge_attrs)
    dot.edge('Algo', 'Models', label='منجر به ساخت', **flow_edge_attrs)

# لایه ۴: خروجی‌های نهایی پیش‌بینی
with dot.subgraph(name='cluster_layer4') as l4:
    l4.attr(label='لایه ۴: خروجی‌های نهایی پیش‌بینی', style='filled,rounded', color=L4_NODE_BORDER, fillcolor=L4_COLOR, fontname="Tahoma", fontsize="12")
    l4.node('PredictionGeneration', 'فرآیند تولید پیش‌بینی‌های نهایی', fillcolor=L4_NODE_FILL, color=L4_NODE_BORDER)
    l4.node('DemandPrediction', 'الف) پیش‌بینی دقیق تقاضا', fillcolor=L4_NODE_FILL, color=L4_NODE_BORDER)
    # حذف تگ‌های <b> از اینجا
    l4.node('PricePrediction', 'ب) پیش‌بینی قیمت\n(پایان)', **end_node_attrs)

    dot.edge('Models', 'PredictionGeneration', label='ورودی برای', **flow_edge_attrs)
    dot.edge('PredictionGeneration', 'DemandPrediction', **{**has_a_edge_attrs, 'label': 'خروجی آن شامل (has-a)'})
    dot.edge('PredictionGeneration', 'PricePrediction', **{**has_a_edge_attrs, 'label': 'خروجی اصلی آن شامل (has-a)'})
    dot.edge('DemandPrediction', 'PricePrediction', label='ورودی کلیدی و تاثیرگذار بر', **flow_edge_attrs)

# رندر و ذخیره نمودار
try:
    file_path_base = 'tree_ecommerce_price_prediction_styled_no_b_tags'

    dot.render(file_path_base, format='png', view=False, cleanup=True)
    print(f"نمودار با موفقیت در فایل '{file_path_base}.png' ذخیره شد.")

    dot.render(file_path_base, format='pdf', view=False, cleanup=True)
    print(f"نمودار با موفقیت در فایل '{file_path_base}.pdf' ذخیره شد.")

    print(f"فایل منبع DOT نیز با نام '{file_path_base}.gv' ایجاد و (در صورت تنظیم cleanup=True) حذف شد.")
    print("برای مشاهده، فایل‌های PNG و PDF را باز کنید.")
    print("توجه: برای اجرای صحیح این کد، نرم‌افزار Graphviz باید روی سیستم شما نصب باشد و به PATH سیستم اضافه شده باشد.")

except Exception as e:
    print(f"خطا در رندر کردن نمودار: {e}")
    print("لطفاً مطمئن شوید که Graphviz به درستی نصب شده و در PATH سیستم قرار دارد.")