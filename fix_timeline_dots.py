import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Remove the old conflicting max-width:640px media query
old_mq = '''@media(max-width:640px){
  .tl-wrap{max-width:95vw;}
  .tl-item{grid-template-columns:0 24px 1fr;}
  .tl-card-left{display:none;}
  .tl-card-right{margin-left:12px;text-align:left;}
  .tl-card-left.tl-show-mobile{display:block;grid-column:3;margin-left:12px;text-align:left;}
}'''
html = html.replace(old_mq, '')

# 2. Update the max-width:768px timeline css to use flexbox heavily
old_tl_mobile = '''  /* Timeline fixes for mobile (cards take full width) */
  .tl-wrap { margin-top: 40px; }
  .tl-wrap::before { left: 24px; opacity: 0.5; }
  .tl-item { grid-template-columns: 48px 1fr !important; gap: 0 !important; margin-bottom: 30px !important; }
  .tl-dot { grid-column: 1; margin-left:16px; width: 14px; height: 14px; }
  .tl-card-left, .tl-card-right { 
    grid-column: 2; margin: 0 !important; padding: 20px 18px !important; text-align: left !important;
  }
  .tl-card-left .tl-icon, .tl-card-right .tl-icon { justify-content: flex-start !important; }
  .tl-empty { display: none; }'''

new_tl_mobile = '''  /* Timeline fixes for mobile (cards take full width) */
  .tl-wrap { margin-top: 40px; }
  .tl-wrap::before { left: 23px; opacity: 0.5; }
  .tl-item { 
    display: flex !important; flex-direction: row !important; align-items: center !important; 
    margin-bottom: 30px !important; 
  }
  .tl-dot { 
    order: 1 !important; flex-shrink: 0 !important; 
    margin: 0 18px 0 15px !important; width: 16px !important; height: 16px !important; 
  }
  .tl-card-left, .tl-card-right { 
    order: 2 !important; flex: 1 !important; 
    margin: 0 !important; padding: 20px 18px !important; text-align: left !important;
    display: block !important;
  }
  .tl-card-left .tl-icon, .tl-card-right .tl-icon { justify-content: flex-start !important; }
  .tl-empty { display: none !important; }'''

html = html.replace(old_tl_mobile, new_tl_mobile)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Timeline mobile CSS fixed by forcing flex order.')
