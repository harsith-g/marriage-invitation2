import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# The container where layers live:
# <div id="diorama">
#   <div class="sticky">
#     <!-- L1: Sky -->
#     ...
#     <!-- L7: TOP FLAP -->

# We need to extract the exact text from `<!-- L1: Sky -->` all the way down to just before `<!-- L3: Names` or so.
# But since `l-names` is L3, let's just strip l-sky, l-stars, l-clouds, l-arch, l-balloon, l-front.

def remove_layer(html_str, start_marker, end_marker):
    start_idx = html_str.find(start_marker)
    if start_idx == -1: return html_str
    # find next layer comment as end boundary or something
    end_idx = html_str.find(end_marker, start_idx)
    if end_idx != -1:
        return html_str[:start_idx] + html_str[end_idx:]
    return html_str

# Replace everything from "<!-- L1" up to "<!-- L3" with the video
start_scene = html.find('<!-- L1: Sky -->')
end_l3 = html.find('<!-- L3: Names')

video_html = '''<!-- Video Background -->
    <video id="bg-video" class="dl" src="bg_video.mp4" autoplay loop muted playsinline
           style="object-fit: cover; width: 100%; height: 100vh; z-index: 1; filter: saturate(1.2) contrast(1.1); pointer-events:none;"></video>
    
    <!-- Video Dark Overlay for readability -->
    <div class="dl" style="z-index: 2; width:100%; height:100%; background: linear-gradient(180deg, rgba(26,5,5,0.4) 0%, rgba(13,2,2,0.85) 100%); pointer-events:none;"></div>

    '''

html = html[:start_scene] + video_html + html[end_l3:]

# Now remove l-arch, l-balloon, l-front (L4, L5, L6)
# They are between L3 and L7
start_l4 = html.find('<!-- L4: Architecture arch -->')
end_l7 = html.find('<!-- L7: TOP FLAP -->')
if start_l4 != -1 and end_l7 != -1:
    html = html[:start_l4] + html[end_l7:]

# Update Javascript: remove references to removed elements
# Look for:
# lFlap.style.transform='translateY('+(-p*110)+'%)';
# lFront.style.transform='translateY('+(-p*18)+'%)';
# lArch.style.transform='translateY('+(-p*9)+'%)';
# lBalloon.style.transform='translateY('+(-p*5)+'%)';
# lClouds.style.transform='translateY('+(p*4)+'%)';

js_old = '''  lFlap.style.transform='translateY('+(-p*110)+'%)';
  lFront.style.transform='translateY('+(-p*18)+'%)';
  lArch.style.transform='translateY('+(-p*9)+'%)';
  lBalloon.style.transform='translateY('+(-p*5)+'%)';
  lClouds.style.transform='translateY('+(p*4)+'%)';'''

js_new = '''  lFlap.style.transform='translateY('+(-p*110)+'%)';
  // Video parallax (moves up slightly slower than flap)
  document.getElementById('bg-video').style.transform='translateY('+(p*15)+'%)';
  document.getElementById('l-names').style.transform='translateY('+(p*25)+'%)';'''

html = html.replace(js_old, js_new)

# Also remove javascript layer element lookups that no longer exist
# var diorama=document.getElementById('diorama'),
#     lFlap=document.getElementById('l-flap'),
#     lFront=document.getElementById('l-front'),
#     ...

lookup_old = '''var diorama=document.getElementById('diorama'),
    lFlap=document.getElementById('l-flap'),
    lFront=document.getElementById('l-front'),
    lArch=document.getElementById('l-arch'),
    lBalloon=document.getElementById('l-balloon'),
    lClouds=document.getElementById('l-clouds'),
    lNames=document.getElementById('l-names'),
    ticking=false;'''

lookup_new = '''var diorama=document.getElementById('diorama'),
    lFlap=document.getElementById('l-flap'),
    lNames=document.getElementById('l-names'),
    ticking=false;'''

html = html.replace(lookup_old, lookup_new)

# Ensure flap remains red because the previous script might have made it dark mode.
# Well, the video is red, the flap was red in modify_theme.
# Just write the file.
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Video replaced SVG diorama successfully. Final size:', len(html)//1024, 'KB')
