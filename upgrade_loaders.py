import re

files = {
    '2023_details.html': {
        'id': 'stellar-preloader',
        'css': """        /* Ambient floating particles */
        .ambient-particle { position: absolute; bottom: -5vh; border-radius: 50%; pointer-events: none; opacity: 0; background: radial-gradient(circle, #fff 0%, rgba(253,121,168,0.8) 40%, rgba(253,121,168,0) 80%); animation: floatParticle linear infinite; z-index: 15; }
        @keyframes floatParticle { 0% { transform: translateY(0) scale(0.5); opacity: 0; } 20% { opacity: 0.8; } 80% { opacity: 0.6; } 100% { transform: translateY(-110vh) scale(1.5); opacity: 0; } }
        .glowing-orb { position: absolute; border-radius: 50%; background: linear-gradient(45deg, #a29bfe, #fd79a8); filter: blur(80px); opacity: 0.25; z-index: 1; animation: orbFloat 10s infinite alternate ease-in-out; pointer-events: none; }
        @keyframes orbFloat { 0% { transform: translate(0, 0) scale(1); } 100% { transform: translate(50px, -50px) scale(1.2); } }
        .progress-box { width: 320px; height: 6px; background: rgba(255, 255, 255, 0.05); margin: 20px auto 0; position: relative; overflow: hidden; border-radius: 20px; box-shadow: inset 0 0 10px rgba(0,0,0,0.5), 0 0 15px rgba(253, 121, 168, 0.2); border: 1px solid rgba(255, 255, 255, 0.1); z-index: 20; }
        .progress-bar { height: 100%; width: 0%; background: linear-gradient(90deg, #fd79a8, #a29bfe, #fd79a8); background-size: 200% 100%; border-radius: 20px; animation: fillProgress 3.5s cubic-bezier(0.1, 0.8, 0.3, 1) forwards, shimmer 2s linear infinite; box-shadow: 0 0 20px #fd79a8; }
        @keyframes fillProgress { 0% { width: 0%; } 20% { width: 15%; } 50% { width: 60%; } 80% { width: 85%; } 100% { width: 100%; } }
        @keyframes shimmer { 0% { background-position: 200% 0; } 100% { background-position: -200% 0; } }
</style>""",
        'html_add': """            <div class="progress-box"><div class="progress-bar"></div></div>
            <div class="loading-subtext">Preparing your memories...</div>
"""
    },
    '2024_details.html': {
        'id': 'sunburst-preloader',
        'css': """        /* Ambient floating particles */
        .ambient-particle { position: absolute; bottom: -5vh; border-radius: 50%; pointer-events: none; opacity: 0; background: radial-gradient(circle, #fff 0%, rgba(255,118,117,0.8) 40%, rgba(255,118,117,0) 80%); animation: floatParticle linear infinite; z-index: 15; }
        @keyframes floatParticle { 0% { transform: translateY(0) scale(0.5); opacity: 0; } 20% { opacity: 0.8; } 80% { opacity: 0.6; } 100% { transform: translateY(-110vh) scale(1.5); opacity: 0; } }
        .glowing-orb { position: absolute; border-radius: 50%; background: linear-gradient(45deg, #fab1a0, #ff7675); filter: blur(80px); opacity: 0.25; z-index: 1; animation: orbFloat 10s infinite alternate ease-in-out; pointer-events: none; }
        @keyframes orbFloat { 0% { transform: translate(0, 0) scale(1); } 100% { transform: translate(50px, -50px) scale(1.2); } }
        .progress-box { width: 320px; height: 6px; background: rgba(255, 255, 255, 0.05); margin: 20px auto 0; position: relative; overflow: hidden; border-radius: 20px; box-shadow: inset 0 0 10px rgba(0,0,0,0.5), 0 0 15px rgba(255, 118, 117, 0.2); border: 1px solid rgba(255, 255, 255, 0.1); z-index: 20; }
        .progress-bar { height: 100%; width: 0%; background: linear-gradient(90deg, #ff7675, #fab1a0, #ff7675); background-size: 200% 100%; border-radius: 20px; animation: fillProgress 3.5s cubic-bezier(0.1, 0.8, 0.3, 1) forwards, shimmer 2s linear infinite; box-shadow: 0 0 20px #ff7675; }
        .loading-subtext { font-family: 'Montserrat', sans-serif; font-size: 1rem; color: #fff; margin-top: 25px; letter-spacing: 3px; text-transform: uppercase; animation: pulseSubtext 2s infinite; font-weight: bold; text-align: center; }
        @keyframes pulseSubtext { 0%, 100% { opacity: 0.7; } 50% { opacity: 1; text-shadow: 0 0 15px rgba(255,255,255,0.8); } }
        @keyframes fillProgress { 0% { width: 0%; } 20% { width: 15%; } 50% { width: 60%; } 80% { width: 85%; } 100% { width: 100%; } }
        @keyframes shimmer { 0% { background-position: 200% 0; } 100% { background-position: -200% 0; } }
</style>""",
        'html_add': """        <div class="progress-box"><div class="progress-bar"></div></div>
        <div class="loading-subtext">Gathering warmth...</div>
"""
    },
    '2025_details.html': {
        'id': 'hex-preloader',
        'css': """        /* Ambient floating particles */
        .ambient-particle { position: absolute; bottom: -5vh; border-radius: 50%; pointer-events: none; opacity: 0; background: radial-gradient(circle, #fff 0%, rgba(255,71,87,0.8) 40%, rgba(255,71,87,0) 80%); animation: floatParticle linear infinite; z-index: 15; }
        @keyframes floatParticle { 0% { transform: translateY(0) scale(0.5); opacity: 0; } 20% { opacity: 0.8; } 80% { opacity: 0.6; } 100% { transform: translateY(-110vh) scale(1.5); opacity: 0; } }
        .glowing-orb { position: absolute; border-radius: 50%; background: linear-gradient(45deg, #ff4757, #eccc68); filter: blur(80px); opacity: 0.15; z-index: 1; animation: orbFloat 10s infinite alternate ease-in-out; pointer-events: none; }
        @keyframes orbFloat { 0% { transform: translate(0, 0) scale(1); } 100% { transform: translate(50px, -50px) scale(1.2); } }
        .progress-box { width: 320px; height: 6px; background: rgba(255, 255, 255, 0.05); margin: 20px auto 0; position: relative; overflow: hidden; border-radius: 20px; box-shadow: inset 0 0 10px rgba(0,0,0,0.5), 0 0 15px rgba(255, 71, 87, 0.2); border: 1px solid rgba(255, 255, 255, 0.1); z-index: 20; }
        .progress-bar { height: 100%; width: 0%; background: linear-gradient(90deg, #ff4757, #eccc68, #ff4757); background-size: 200% 100%; border-radius: 20px; animation: fillProgress 3.5s cubic-bezier(0.1, 0.8, 0.3, 1) forwards, shimmer 2s linear infinite; box-shadow: 0 0 20px #ff4757; }
        .loading-subtext { font-family: 'Montserrat', sans-serif; font-size: 1rem; color: #fff; margin-top: 25px; letter-spacing: 3px; text-transform: uppercase; animation: pulseSubtext 2s infinite; font-weight: bold; text-align: center; }
        @keyframes pulseSubtext { 0%, 100% { opacity: 0.7; } 50% { opacity: 1; text-shadow: 0 0 15px rgba(255,255,255,0.8); } }
        @keyframes fillProgress { 0% { width: 0%; } 20% { width: 15%; } 50% { width: 60%; } 80% { width: 85%; } 100% { width: 100%; } }
        @keyframes shimmer { 0% { background-position: 200% 0; } 100% { background-position: -200% 0; } }
</style>""",
        'html_add': """        <div class="progress-box"><div class="progress-bar"></div></div>
        <div class="loading-subtext">Initializing the future...</div>
"""
    }
}

js_logic = """
            const loaderDiv = document.getElementById('PRELOADER_ID');
            const particlesContainer = document.createElement('div');
            particlesContainer.id = 'particles';
            particlesContainer.style.position = 'absolute';
            particlesContainer.style.inset = '0';
            loaderDiv.appendChild(particlesContainer);

            for(let i = 0; i < 50; i++) {
                let p = document.createElement('div');
                p.className = 'ambient-particle';
                let size = Math.random() * 8 + 4;
                p.style.width = size + 'px';
                p.style.height = size + 'px';
                p.style.left = Math.random() * 100 + 'vw';
                p.style.animationDuration = (Math.random() * 5 + 4) + 's';
                p.style.animationDelay = Math.random() * 3 + 's';
                particlesContainer.appendChild(p);
            }
            for(let i = 0; i < 4; i++) {
                let orb = document.createElement('div');
                orb.className = 'glowing-orb';
                let size = Math.random() * 300 + 200;
                orb.style.width = size + 'px';
                orb.style.height = size + 'px';
                orb.style.left = (Math.random() * 80) + 'vw';
                orb.style.top = (Math.random() * 80) + 'vh';
                orb.style.animationDelay = Math.random() * 5 + 's';
                orb.style.animationDuration = (Math.random() * 10 + 10) + 's';
                loaderDiv.appendChild(orb);
            }
"""

for fname, data in files.items():
    with open(fname, 'r') as f:
        content = f.read()

    # 1. Update CSS
    if '.progress-box' not in content:
        content = content.replace('</style>', data['css'])

    # 2. Update HTML
    if '<div class="progress-box">' not in content:
        # We need to insert html_add right after the <div class="loading-text"> block
        loading_text_end = """        </div>
    </div>

"""
        if fname == '2023_details.html':
            # 2023 has laser-box, remove it
            content = re.sub(r'<div class="laser-box">.*</div>\s*</div>\s*<div class="loading-subtext">Awakening romance\.\.\.</div>', data['html_add'], content, flags=re.DOTALL)
            # Remove old CSS for laser box
            content = re.sub(r'\.laser-box \{.*?@keyframes laserProgress \{.*?\}', '', content, flags=re.DOTALL)
        else:
            # find loading-text end
            content = re.sub(r'(<div class="loading-text">[\s\S]*?</div>)', r'\1\n' + data['html_add'], content)

    # 3. Update JS
    if 'ambient-particle' not in content[content.find('<script>'):]:
        js_inject = js_logic.replace('PRELOADER_ID', data['id'])
        # place before setTimeout(() => { preloader.classList.add('hidden');
        content = content.replace("setTimeout(() => {", js_inject + "\n            setTimeout(() => {", 1)

    # Note: the code to fix the 2023 laser bug might have overlapped. Wait, in 2023 I just replaced the laser-box.
    # let's be careful with 2023.
    
    with open(fname, 'w') as f:
        f.write(content)
