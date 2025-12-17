import graphviz
import os

# To use Arial, ensure it's installed on your system. Otherwise, Tahoma is a safe alternative.
FONT_NAME = 'Arial'


# To avoid issues with finding the Graphviz installation (uncomment if needed)
# os.environ["PATH"] += os.pathsep + 'C:/Program Files/Graphviz/bin/'

def create_final_enhanced_graph():
    """
    Creates the final, professional graph with an enhanced, more visible default node color.
    Outputs in both high-resolution PNG and scalable SVG formats.
    """
    dot = graphviz.Digraph('EcommerceEnhancedGraph', engine='dot')

    # Graph attributes for a formal, top-down layout
    dot.attr(
        rankdir='TB',
        splines='ortho',
        nodesep='0.5',
        ranksep='1.0',
        fontname=FONT_NAME
    )

    # Increase DPI for High-Quality PNG Output
    dot.attr(dpi='300')

    # --- Color Palette with Enhanced Default Color ---
    colors = {
        'root_fill': '#2d3e50',  # Deep Slate Blue (No Change)
        'outcome_fill': '#16a085',  # Strong Teal (No Change)

        # CHANGE: Default node color changed to a soft, light blue for better visibility.
        'default_fill': '#EAF2F8',

        'font_light': 'white',
        'font_dark': 'black',
        'border_edge': '#424242'  # Dark grey for borders and edges
    }

    # --- Global Styles ---
    dot.attr('node', shape='ellipse', style='filled', fontcolor=colors['font_dark'],
             fillcolor=colors['default_fill'], color=colors['border_edge'], fontsize='12')
    dot.attr('edge', color=colors['border_edge'], penwidth='1.5')

    # == 1. Define All Nodes and Their Persian Labels ==
    nodes = {
        'ecommerce': 'تجارت الکترونیک',
        'online_store': 'فروشگاه اینترنتی',
        'after_sales': 'خدمات پس از فروش',
        'channel_analysis': 'تجزیه و تحلیل کانال',
        'increase_sales': 'افزایش فروش',
        'product_page_optimization': 'بهینه‌سازی صفحه محصول',
        'ux': 'تجربه کاربری',
        'ui_design': 'طراحی رابط کاربری',
        'speed_optimization': 'بهینه‌سازی سرعت سایت',
        'digital_marketing': 'بازاریابی دیجیتال',
        'targeted_ads': 'تبلیغات هدفمند',
        'online_ads': 'تبلیغات آنلاین',
        'conversion_rate': 'افزایش نرخ تبدیل',
        'content_marketing': 'بازاریابی محتوا',
        'customer_communication': 'ارتباط با مشتریان',
        'social_media_marketing': 'بازاریابی شبکه‌های اجتماعی',
        'brand_awareness': 'افزایش آگاهی از برند',
        'display_marketing': 'بازاریابی نمایشی',
        'cyber_security': 'امنیت سایبری',
        'fraud_risk_management': 'مدیریت تقلب و ریسک',
        'risk_analysis': 'تحلیل داده',
        'ml_measurement': 'اندازه‌گیری و یادگیری ماشین',
        'digital_identity': 'تشخیص هویت دیجیتال',
        'threat_id': 'شناسایی تهدیدات',
        'data_protection': 'حفاظت اطلاعات',
        'user_data_security': 'امنیت داده کاربران',
        'reduce_threats': 'کاهش تهدیدها',
        'recommendations': 'شخصی‌سازی پیشنهادات',
        'smart_logistics': 'لجستیک هوشمند',
        'loss_reduction': 'کاهش تلفات',
        'order_tracking': 'ردیابی سفارش',
        'route_optimization': 'بهینه‌سازی مسیر ارسال',
        'price_optimization': 'بهینه‌سازی قیمت و درآمد',
        'econometrics': 'اقتصادسنجی',
        'price_prediction': 'پیش‌بینی قیمت'
    }

    # Create all nodes with default styling
    for key, label in nodes.items():
        dot.node(key, label)

    # == 2. Override Styles for Key Nodes (No Change Here) ==
    # Root Node
    dot.node('ecommerce', nodes['ecommerce'], fillcolor=colors['root_fill'],
             fontcolor=colors['font_light'], fontsize='16', penwidth='2')
    # Outcome Node
    dot.node('price_prediction', nodes['price_prediction'], fillcolor=colors['outcome_fill'],
             fontcolor=colors['font_light'], fontsize='14', penwidth='2', style='filled,bold')

    # == 3. Define All Edges ==
    # The structure remains unchanged.
    dot.edge('ecommerce', 'online_store')
    dot.edge('ecommerce', 'digital_marketing')
    dot.edge('ecommerce', 'cyber_security')
    dot.edge('ecommerce', 'smart_logistics')
    dot.edge('ecommerce', 'price_optimization')
    dot.edge('online_store', 'after_sales');
    dot.edge('online_store', 'increase_sales');
    dot.edge('online_store', 'ux');
    dot.edge('online_store', 'speed_optimization');
    dot.edge('after_sales', 'channel_analysis');
    dot.edge('increase_sales', 'product_page_optimization');
    dot.edge('ux', 'ui_design');
    dot.edge('digital_marketing', 'targeted_ads');
    dot.edge('digital_marketing', 'content_marketing');
    dot.edge('digital_marketing', 'social_media_marketing');
    dot.edge('digital_marketing', 'display_marketing');
    dot.edge('targeted_ads', 'online_ads');
    dot.edge('online_ads', 'conversion_rate');
    dot.edge('content_marketing', 'customer_communication');
    dot.edge('social_media_marketing', 'brand_awareness');
    dot.edge('cyber_security', 'fraud_risk_management');
    dot.edge('cyber_security', 'data_protection');
    dot.edge('fraud_risk_management', 'risk_analysis');
    dot.edge('fraud_risk_management', 'ml_measurement');
    dot.edge('fraud_risk_management', 'digital_identity');
    dot.edge('fraud_risk_management', 'threat_id');
    dot.edge('data_protection', 'user_data_security');
    dot.edge('user_data_security', 'reduce_threats');
    dot.edge('user_data_security', 'recommendations');
    dot.edge('smart_logistics', 'loss_reduction');
    dot.edge('smart_logistics', 'order_tracking');
    dot.edge('smart_logistics', 'route_optimization');
    dot.edge('price_optimization', 'econometrics');
    dot.edge('econometrics', 'price_prediction');

    # --- Render in Multiple High-Quality Formats ---
    output_filename = 'ecommerce_final_enhanced_quality'

    # 1. Render as a high-resolution PNG
    dot.render(output_filename, format='png', view=True, cleanup=True)
    print(f"High-resolution PNG saved as: {output_filename}.png")

    # 2. Render as a Scalable Vector Graphic (SVG) - RECOMMENDED
    dot.render(output_filename, format='svg', cleanup=True)
    print(f"Scalable Vector Graphic (SVG) saved as: {output_filename}.svg")


# Run the function
if __name__ == '__main__':
    create_final_enhanced_graph()