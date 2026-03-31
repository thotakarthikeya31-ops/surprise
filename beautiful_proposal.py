import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtWebEngineWidgets import QWebEngineView

html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>A Special Message For You ❤️</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&family=Dancing+Script:wght@400;700&family=Great+Vibes&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
    <style>
        :root {
            --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            --secondary-gradient: linear-gradient(45deg, #ff6b6b, #feca57);
            --accent-gradient: linear-gradient(45deg, #00d2d3, #54a0ff);
            --love-gradient: linear-gradient(45deg, #ff9ff3, #f368e0);
            --glass-bg: rgba(255, 255, 255, 0.1);
            --glass-border: rgba(255, 255, 255, 0.2);
            --text-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
            --box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Poppins', sans-serif;
            background: var(--primary-gradient);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            position: relative;
            cursor: default;
        }

        .background-animation {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: 
                radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
                radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.3) 0%, transparent 50%),
                radial-gradient(circle at 40% 40%, rgba(120, 219, 226, 0.3) 0%, transparent 50%);
            animation: backgroundShift 15s ease-in-out infinite alternate;
        }

        .background-particles {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            overflow: hidden;
        }

        .particle {
            position: absolute;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.1);
            animation: particleFloat 8s linear infinite;
        }

        @keyframes backgroundShift {
            0% { transform: scale(1) rotate(0deg); }
            100% { transform: scale(1.1) rotate(2deg); }
        }

        @keyframes particleFloat {
            from { transform: translateY(100vh) scale(0); opacity: 0; }
            10% { opacity: 1; }
            90% { opacity: 1; }
            to { transform: translateY(-10vh) scale(1); opacity: 0; }
        }

        .container {
            background: var(--glass-bg);
            backdrop-filter: blur(25px);
            border-radius: 25px;
            padding: 50px;
            max-width: 550px;
            width: 90%;
            box-shadow: var(--box-shadow);
            border: 1px solid var(--glass-border);
            text-align: center;
            position: relative;
            z-index: 10;
            animation: containerEntrance 1.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            transform-style: preserve-3d;
        }

        @keyframes containerEntrance {
            0% {
                opacity: 0;
                transform: translateY(50px) scale(0.9) rotateX(10deg);
            }
            100% {
                opacity: 1;
                transform: translateY(0) scale(1) rotateX(0deg);
            }
        }

        .container::before {
            content: '';
            position: absolute;
            top: -2px;
            left: -2px;
            right: -2px;
            bottom: -2px;
            background: linear-gradient(45deg, #ff6b6b, #feca57, #48dbfb, #0abde3, #ff9ff3, #f368e0);
            border-radius: 27px;
            z-index: -1;
            animation: borderGlow 3s ease-in-out infinite alternate;
            opacity: 0.7;
        }

        @keyframes borderGlow {
            0% { opacity: 0.3; }
            100% { opacity: 0.8; }
        }

        h1 {
            font-family: 'Great Vibes', cursive;
            font-size: 3.5rem;
            color: #fff;
            margin-bottom: 25px;
            text-shadow: var(--text-shadow);
            animation: titleGlow 2s ease-in-out infinite alternate;
            position: relative;
        }

        @keyframes titleGlow {
            0% { text-shadow: var(--text-shadow); }
            100% { text-shadow: 0 0 30px rgba(255, 255, 255, 0.8), 0 0 40px rgba(255, 119, 198, 0.6); }
        }

        h1::after {
            content: '💖';
            position: absolute;
            top: -10px;
            right: -30px;
            animation: heartbeat 1.5s ease-in-out infinite;
            font-size: 1.5rem;
        }

        @keyframes heartbeat {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.2); }
        }

        p {
            color: #fff;
            font-size: 1.3rem;
            margin-bottom: 35px;
            line-height: 1.7;
            font-weight: 300;
        }

        .start-btn {
            background: var(--secondary-gradient);
            color: white;
            border: none;
            padding: 18px 40px;
            font-size: 1.2rem;
            font-weight: 600;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            box-shadow: 0 8px 25px rgba(255, 107, 107, 0.4);
            position: relative;
            overflow: hidden;
        }

        .start-btn::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
            transition: left 0.5s;
        }

        .start-btn:hover::before {
            left: 100%;
        }

        .start-btn:hover {
            transform: translateY(-3px) scale(1.05);
            box-shadow: 0 12px 35px rgba(255, 107, 107, 0.6);
        }

        .start-btn:active {
            transform: translateY(-1px) scale(1.02);
        }

        #typing {
            color: #fff;
            font-size: 1.2rem;
            margin: 25px 0;
            min-height: 80px;
            line-height: 1.6;
            font-style: italic;
            position: relative;
        }

        #proposal {
            display: none;
            animation: proposalReveal 1s ease-out;
        }

        @keyframes proposalReveal {
            0% {
                opacity: 0;
                transform: translateY(20px) scale(0.95);
            }
            100% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        .proposal-text {
            font-size: 1.5rem;
            margin-bottom: 35px;
            color: #fff;
            font-weight: 400;
            position: relative;
        }

        .proposal-text::before,
        .proposal-text::after {
            content: '💕';
            position: absolute;
            top: -5px;
            font-size: 1.2rem;
            animation: sparkle 2s ease-in-out infinite;
        }

        .proposal-text::before { left: -25px; }
        .proposal-text::after { right: -25px; animation-delay: 1s; }

        @keyframes sparkle {
            0%, 100% { transform: scale(1) rotate(0deg); opacity: 0.7; }
            50% { transform: scale(1.3) rotate(180deg); opacity: 1; }
        }

        .buttons {
            display: flex;
            justify-content: center;
            gap: 25px;
            flex-wrap: wrap;
        }

        .btn {
            padding: 15px 30px;
            font-size: 1.1rem;
            font-weight: 600;
            border: none;
            border-radius: 30px;
            cursor: pointer;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            min-width: 120px;
            position: relative;
            overflow: hidden;
        }

        .btn::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: inherit;
            border-radius: inherit;
            transform: scale(0);
            transition: transform 0.4s ease;
        }

        .btn:hover::before {
            transform: scale(1.1);
        }

        #yes {
            background: var(--accent-gradient);
            color: white;
            box-shadow: 0 6px 20px rgba(0, 210, 211, 0.4);
        }

        #yes:hover {
            transform: translateY(-3px) scale(1.08);
            box-shadow: 0 10px 30px rgba(0, 210, 211, 0.6);
        }

        #no {
            background: var(--love-gradient);
            color: white;
            box-shadow: 0 6px 20px rgba(255, 159, 243, 0.4);
        }

        #no:hover {
            transform: translateY(-3px) scale(1.08);
            box-shadow: 0 10px 30px rgba(255, 159, 243, 0.6);
        }

        #final {
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%) scale(0) rotate(-10deg);
            font-size: 3.5rem;
            color: #fff;
            text-shadow: 0 0 40px rgba(255, 255, 255, 0.9);
            font-family: 'Great Vibes', cursive;
            transition: all 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            z-index: 20;
            text-align: center;
            opacity: 0;
        }

        #final.show {
            transform: translate(-50%, -50%) scale(1) rotate(0deg);
            opacity: 1;
        }

        .floating-element {
            position: absolute;
            pointer-events: none;
            z-index: 5;
        }

        .heart {
            font-size: 28px;
            color: #ff6b6b;
            animation: heartFloat 8s linear infinite;
            filter: drop-shadow(0 0 5px rgba(255, 107, 107, 0.5));
        }

        .rose {
            font-size: 24px;
            color: #e17055;
            animation: roseFloat 10s linear infinite;
            filter: drop-shadow(0 0 5px rgba(225, 112, 85, 0.5));
        }

        .star {
            font-size: 20px;
            color: #fdcb6e;
            animation: starFloat 6s linear infinite;
            filter: drop-shadow(0 0 5px rgba(253, 203, 110, 0.5));
        }

        .butterfly {
            font-size: 22px;
            color: #a29bfe;
            animation: butterflyFloat 12s linear infinite;
            filter: drop-shadow(0 0 5px rgba(162, 155, 254, 0.5));
        }

        @keyframes heartFloat {
            0% { transform: translateY(100vh) rotate(0deg) scale(0.8); opacity: 0; }
            10% { opacity: 1; }
            90% { opacity: 1; }
            100% { transform: translateY(-10vh) rotate(360deg) scale(1.2); opacity: 0; }
        }

        @keyframes roseFloat {
            0% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
            10% { opacity: 1; }
            90% { opacity: 1; }
            100% { transform: translateY(-10vh) rotate(-180deg); opacity: 0; }
        }

        @keyframes starFloat {
            0% { transform: translateY(100vh) scale(0.5); opacity: 0; }
            10% { opacity: 1; }
            50% { transform: translateY(50vh) scale(1); }
            90% { opacity: 1; }
            100% { transform: translateY(-10vh) scale(1.5); opacity: 0; }
        }

        @keyframes butterflyFloat {
            0% { transform: translateY(100vh) translateX(-20px); opacity: 0; }
            10% { opacity: 1; }
            50% { transform: translateY(50vh) translateX(20px); }
            90% { opacity: 1; }
            100% { transform: translateY(-10vh) translateX(-20px); opacity: 0; }
        }

        .cursor {
            display: inline-block;
            width: 3px;
            height: 1.3em;
            background: linear-gradient(45deg, #ff6b6b, #feca57);
            animation: cursorBlink 1.2s infinite;
            margin-left: 3px;
            border-radius: 2px;
        }

        @keyframes cursorBlink {
            0%, 50% { opacity: 1; }
            51%, 100% { opacity: 0; }
        }

        @media (max-width: 600px) {
            .container {
                padding: 35px 25px;
                margin: 20px;
                max-width: 95%;
            }
            h1 {
                font-size: 2.8rem;
            }
            .buttons {
                flex-direction: column;
                align-items: center;
                gap: 15px;
            }
            .btn {
                width: 200px;
                padding: 12px 25px;
            }
            #final {
                font-size: 2.5rem;
                padding: 0 20px;
            }
        }

        @media (max-width: 400px) {
            h1 {
                font-size: 2.3rem;
            }
            .container {
                padding: 25px 20px;
            }
        }
    </style>
</head>
<body>
    <div class="background-animation"></div>
    <div class="background-particles" id="particles"></div>

    <div class="container" id="card">
        <h1>My Dearest Love</h1>
        <p>I have something incredibly special to share with you...</p>
        <button class="start-btn" onclick="start()">Begin Our Journey ✨</button>

        <div id="typing"></div>

        <div id="proposal">
            <p class="proposal-text">Will you be my girlfriend and make me the happiest person alive?</p>
            <div class="buttons">
                <button class="btn" id="yes" onclick="yes()">YES! 💍</button>
                <button class="btn" id="no" onmouseover="moveNo()">Maybe Later 🙈</button>
            </div>
        </div>
    </div>

    <div id="final">You Just Made My Dreams Come True! 🎉💕</div>

    <audio autoplay loop>
        <source src="https://cdn.pixabay.com/download/audio/2022/10/30/audio_5f5b65b0b4.mp3?filename=romantic-background-124497.mp3" type="audio/mpeg">
    </audio>

    <script>
        // Create background particles
        function createParticle() {
            const particle = document.createElement('div');
            particle.className = 'particle';
            particle.style.left = Math.random() * 100 + '%';
            particle.style.width = Math.random() * 6 + 2 + 'px';
            particle.style.height = particle.style.width;
            particle.style.animationDuration = (Math.random() * 4 + 6) + 's';
            particle.style.animationDelay = Math.random() * 2 + 's';
            document.getElementById('particles').appendChild(particle);

            setTimeout(() => {
                particle.remove();
            }, 8000);
        }

        // Create particles continuously
        setInterval(createParticle, 300);

        // Create floating romantic elements
        function createFloatingElement(emoji, className) {
            const element = document.createElement('div');
            element.className = `floating-element ${className}`;
            element.innerHTML = emoji;
            element.style.left = Math.random() * 100 + '%';
            element.style.animationDuration = (Math.random() * 6 + 8) + 's';
            element.style.animationDelay = Math.random() * 3 + 's';
            document.body.appendChild(element);

            setTimeout(() => {
                element.remove();
            }, 14000);
        }

        // Create multiple floating elements with different frequencies
        setInterval(() => {
            createFloatingElement('💖', 'heart');
            if (Math.random() > 0.6) createFloatingElement('🌹', 'rose');
            if (Math.random() > 0.8) createFloatingElement('✨', 'star');
            if (Math.random() > 0.9) createFloatingElement('🦋', 'butterfly');
        }, 600);

        let message = "From the very first moment I saw you, I knew you were someone extraordinary. Your smile has the power to light up the darkest days, your laughter is like music to my soul, and your eyes hold a depth that fascinates me endlessly. You're not just beautiful on the outside – your kindness, your intelligence, your warmth, and your incredible spirit make you absolutely perfect in every way. Every moment with you feels like a beautiful dream I never want to wake from. You inspire me to be a better person every single day... 💕";
        let charIndex = 0;
        let typingElement = document.getElementById('typing');

        function start() {
            document.querySelector('.start-btn').style.display = 'none';
            document.querySelector('.start-btn').style.transform = 'scale(0)';
            setTimeout(() => {
                typeMessage();
            }, 300);
        }

        function typeMessage() {
            if (charIndex < message.length) {
                typingElement.innerHTML = message.substring(0, charIndex + 1) + '<span class="cursor"></span>';
                charIndex++;
                setTimeout(typeMessage, 45);
            } else {
                typingElement.innerHTML = message;
                setTimeout(() => {
                    document.getElementById('proposal').style.display = 'block';
                }, 1500);
            }
        }

        function yes() {
            document.getElementById('card').style.transform = 'scale(0.8) rotate(5deg)';
            document.getElementById('card').style.opacity = '0';
            
            setTimeout(() => {
                document.getElementById('card').style.display = 'none';
                document.getElementById('final').classList.add('show');
            }, 500);

            // Enhanced multi-stage confetti celebration
            const colors = ['#ff6b6b', '#feca57', '#48dbfb', '#0abde3', '#ff9ff3', '#f368e0', '#a29bfe', '#fd79a8'];

            // Initial burst
            confetti({
                particleCount: 200,
                spread: 180,
                origin: { y: 0.6 },
                colors: colors
            });

            // Side bursts
            setTimeout(() => {
                confetti({
                    particleCount: 150,
                    angle: 60,
                    spread: 55,
                    origin: { x: 0 },
                    colors: colors
                });
                confetti({
                    particleCount: 150,
                    angle: 120,
                    spread: 55,
                    origin: { x: 1 },
                    colors: colors
                });
            }, 300);

            // Continuous celebration
            setTimeout(() => {
                const interval = setInterval(() => {
                    confetti({
                        particleCount: 50,
                        spread: 90,
                        origin: { x: Math.random(), y: Math.random() * 0.6 },
                        colors: colors
                    });
                }, 200);

                setTimeout(() => clearInterval(interval), 3000);
            }, 1000);
        }

        function moveNo() {
            const noBtn = document.getElementById('no');
            const container = document.querySelector('.container');
            const containerRect = container.getBoundingClientRect();

            let newLeft, newTop;
            let attempts = 0;
            do {
                newLeft = Math.random() * (containerRect.width - 140) + containerRect.left + 20;
                newTop = Math.random() * (containerRect.height - 60) + containerRect.top + 20;
                attempts++;
            } while (
                Math.abs(newLeft - noBtn.offsetLeft) < 80 && 
                Math.abs(newTop - noBtn.offsetTop) < 80 && 
                attempts < 10
            );

            noBtn.style.position = 'absolute';
            noBtn.style.left = newLeft + 'px';
            noBtn.style.top = newTop + 'px';
            noBtn.style.transition = 'all 0.3s ease';
            
            // Add a fun shake effect
            noBtn.style.animation = 'shake 0.5s ease-in-out';
            setTimeout(() => {
                noBtn.style.animation = '';
            }, 500);
        }

        // Add shake animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes shake {
                0%, 100% { transform: translateX(0); }
                10%, 30%, 50%, 70%, 90% { transform: translateX(-5px); }
                20%, 40%, 60%, 80% { transform: translateX(5px); }
            }
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>
"""

app = QApplication(sys.argv)
window = QMainWindow()
view = QWebEngineView()
view.setHtml(html_content)
window.setCentralWidget(view)
window.setWindowTitle("A Special Message For You ❤️")
window.show()
sys.exit(app.exec_())