import os

# 1. build
os.system('python build2.py')

# 2. modify theme to red/gold
os.system('python modify_theme.py')

# 3. fix timeline grid
os.system('python fix_timeline.py')

# 4. inject gallery
os.system('python inject_gallery.py')

# Rename to index.html for next steps
if os.path.exists('wedding-invitation (1).html'):
    if os.path.exists('index.html'): os.remove('index.html')
    os.rename('wedding-invitation (1).html', 'index.html')

# 5. mobile CSS
os.system('python mobile_fix.py')

# 6. fix timeline dots order
os.system('python fix_timeline_dots.py')

print('--- Rebuild Baseline Complete! ---')

# 7. Safe Video Injection
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_scene = html.find('<!-- L1: Sky -->')
end_l3 = html.find('<!-- L3: Names')

if start_scene != -1 and end_l3 != -1:
    video_html = '''<!-- Video Background -->
    <video id="bg-video" class="dl" src="bg_video.mp4" autoplay loop muted playsinline
           style="object-fit: cover; width: 100%; height: 100vh; z-index: 1; filter: saturate(1.2) contrast(1.1); pointer-events:none;"></video>
    
    <!-- Video Dark Overlay -->
    <div class="dl" style="z-index: 2; width:100%; height:100vh; background: linear-gradient(180deg, rgba(26,5,5,0.4) 0%, rgba(13,2,2,0.85) 100%); pointer-events:none;"></div>
    '''
    
    html = html[:start_scene] + video_html + html[end_l3:]
    print('Injected video layer successfully.')
else:
    print('Failed to find L1 or L3')

start_l4 = html.find('<!-- L4: Architecture arch -->')
end_l7 = html.find('<!-- L7: TOP FLAP -->')
if start_l4 != -1 and end_l7 != -1:
    html = html[:start_l4] + html[end_l7:]
    print('Removed middle layers successfully.')
else:
    print('Failed to find L4 or L7')

# JS Replace
import re

js_pattern = re.compile(r"lFlap\.style\.transform='translateY\('\+\(-p\*110\)\+'%\)';.*?lClouds\.style\.transform='translateY\('\+\(p\*4\)\+'%\)';", re.DOTALL)
js_new = '''  lFlap.style.transform='translateY('+(-p*110)+'%)';
  // Video parallax (moves up slightly slower than flap)
  document.getElementById('bg-video').style.transform='translateY('+(p*15)+'%)';
  document.getElementById('l-names').style.transform='translateY('+(p*25)+'%)';'''

html, num_subs = js_pattern.subn(js_new, html)
if num_subs > 0:
    print('Replaced JS transform successfully.')
else:
    print('Failed to replace JS transform!')

lookup_pattern = re.compile(r"var diorama=document\.getElementById\('diorama'\),.*?ticking=false;", re.DOTALL)
lookup_new = '''var diorama=document.getElementById('diorama'),
    lFlap=document.getElementById('l-flap'),
    lNames=document.getElementById('l-names'),
    ticking=false;'''

html, num_subs = lookup_pattern.subn(lookup_new, html)
if num_subs > 0:
    print('Replaced JS lookup successfully.')
else:
    print('Failed to replace JS lookup!')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Rebuild Complete. Size:', len(html)//1024, 'KB')
