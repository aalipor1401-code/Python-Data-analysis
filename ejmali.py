import graphviz

# --- اطمینان از نصب پیش‌نیازها ---
# 1. نرم‌افزار Graphviz: https://graphviz.org/download/
#    (هنگام نصب در ویندوز، تیک "Add to PATH" را بزنید)
# 2. کتابخانه پایتون: pip install graphviz
# -----------------------------------

# ایجاد یک نمودار جهت‌دار
dot = graphviz.Digraph(name='BMM_Iran_Khodro', strict=True)
dot.attr(compound='true', rankdir='TB') # چیدمان از بالا به پایین
dot.attr(nodesep='0.75', ranksep='1.0') # افزایش فاصله

# --- تعریف داده‌های ایران خودرو ---
vision_text = "Vision (چشم‌انداز):\nتبدیل شدن به خودروساز پیشرو در منطقه خاورمیانه"
goal_text = "Goal (اهداف کلان):\n۱. افزایش تیراژ تولید\n۲. کاهش زیان‌دهی\n۳. حفظ سهم بازار"

strategy_text = "Strategy (راهبرد):\n- توسعه محصولات بر پلتفرم ملی\n- بهینه‌سازی زنجیره تامین"
tactic_text = "Tactic (تاکتیک):\n- اجرای پروژه تارا\n- توسعه موتور EF7\n- مذاکره با قطعه‌سازان"

internal_text = "Internal Influencer (داخلی):\n- نیاز به بقا\n- فشار سهامداران (دولت)"
external_text = "External Influencer (خارجی):\n- تحریم‌های بین‌المللی\n- تقاضای بالای بازار\n- قوانین قیمت‌گذاری دستوری\n- ورود رقبای چینی"

# --- 1. خوشه اصلی BMM (کادر نقطه‌چین) ---
with dot.subgraph(name='cluster_BMM') as bmm:
    bmm.attr(label='Business Motivation Model (IKCO)', style='dashed', color='black', fontsize='14')

    # --- 1a. ردیف بالا (Means و End) ---
    with bmm.subgraph(name='cluster_top_row') as top_row:
        top_row.attr(rank='same', style='invis') # نامرئی

        # خوشه Means (ابزارها)
        with top_row.subgraph(name='cluster_Means') as means:
            means.attr(label='Means', style='filled', color='lightgrey', fontsize='12')
            means.node('mission', 'Mission\n(خالی)', shape='box', style='dashed')
            means.node('coa', 'Course of Action', shape='box') # کادر والد برای استراتژی
            means.node('strategy', strategy_text, shape='box', style='filled', color='lightblue')
            means.node('tactic', tactic_text, shape='box', style='filled', color='lightblue')
            means.node('directive', 'Directive', shape='box') # کادر والد برای قوانین
            means.node('bp', 'Business Policy\n(خالی)', shape='box', style='dashed')
            means.node('br_bmm', 'Business Rule\n(خالی)', shape='box', style='dashed')

        # خوشه End (نتایج)
        with top_row.subgraph(name='cluster_End') as end:
            end.attr(label='End', style='filled', color='lightgrey', fontsize='12')
            end.node('vision', vision_text, shape='box', style='filled', color='lightblue')
            end.node('dr', 'Desired Result', shape='box') # کادر والد برای اهداف
            end.node('goal', goal_text, shape='box', style='filled', color='lightblue')
            end.node('objective', 'Objective\n(خالی)', shape='box', style='dashed')

    # --- 1b. ردیف پایین (Influencer و Assessment) ---
    with bmm.subgraph(name='cluster_bottom_row') as bottom_row:
        bottom_row.attr(rank='same', style='invis') # نامرئی

        # خوشه Influencer (تأثیرگذارها)
        with bottom_row.subgraph(name='cluster_Influencer') as inf:
            inf.attr(label='Influencer', style='filled', color='lightgrey', fontsize='12')
            inf.node('ext_inf', external_text, shape='box', style='filled', color='lightyellow')
            inf.node('int_inf', internal_text, shape='box', style='filled', color='lightyellow')

        # خوشه Assessment (ارزیابی)
        with bottom_row.subgraph(name='cluster_Assessment') as ass:
            ass.attr(label='Assessment', style='filled', color='lightgrey', fontsize='12')
            ass.node('potential', '...of Potential\nImpact of\nInfluencer\n(خالی)', shape='box', style='dashed')

# (از ترسیم بخش‌های خارجی صرف نظر شده تا تمرکز بر داده‌ها باشد)

# --- 4. تعریف فلش‌ها (Edges) ---
# فلش‌های منطقی بر اساس داده‌های ایران خودرو

# تاثیرگذارها بر اهداف اثر می‌گذارند
dot.edge('ext_inf', 'goal', label='اثر می‌گذارد بر')
dot.edge('int_inf', 'goal', label='اثر می‌گذارد بر')

# چشم‌انداز الهام‌بخش اهداف است
dot.edge('vision', 'goal', style='dashed', label='الهام‌بخش')

# اهداف توسط استراتژی‌ها محقق می‌شوند
dot.edge('goal', 'strategy', label='محقق می‌شود توسط')

# استراتژی‌ها توسط تاکتیک‌ها اجرا می‌شوند
dot.edge('strategy', 'tactic', label='اجرا می‌شود توسط')

# (فلش‌های استاندارد دیگر برای حفظ ساختار)
dot.edge('tactic', 'coa', style='invis') # برای حفظ ساختار
dot.edge('strategy', 'coa', style='invis')
dot.edge('goal', 'dr', style='invis')
dot.edge('objective', 'dr', style='invis')
dot.edge('bp', 'directive', style='invis')
dot.edge('br_bmm', 'directive', style='invis')

# --- 5. رندر و ذخیره فایل ---
try:
    dot.render('bmm_iran_khodro_full', view=True, format='pdf')
    print("نمودار BMM ایران خودرو با موفقیت در فایل bmm_iran_khodro_full.pdf ساخته شد.")
except Exception as e:
    print(f"خطا در ساخت نمودار. آیا نرم‌افزار Graphviz را نصب و به PATH سیستم اضافه کرده‌اید؟\n{e}")