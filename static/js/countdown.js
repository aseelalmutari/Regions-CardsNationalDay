// National Day Countdown Timer - Shared Script
class CountdownTimer {
    constructor(elementIds, targetDate = '2025-09-23T00:00:00+03:00') {
        this.targetDate = new Date(targetDate); // Saudi time (UTC+3)
        this.elements = {
            days: document.getElementById(elementIds.days),
            hours: document.getElementById(elementIds.hours),
            minutes: document.getElementById(elementIds.minutes),
            seconds: document.getElementById(elementIds.seconds),
            timer: document.getElementById(elementIds.timer)
        };
        
        this.arabicNumbers = ['٠', '١', '٢', '٣', '٤', '٥', '٦', '٧', '٨', '٩'];
        this.isFinished = false;
        
        this.init();
    }
    
    init() {
        this.updateCountdown();
        this.startTimer();
    }
    
    toArabicNumbers(str) {
        return str.toString().replace(/[0-9]/g, (digit) => this.arabicNumbers[parseInt(digit)]);
    }
    
    updateCountdown() {
        const now = new Date().getTime();
        const distance = this.targetDate.getTime() - now;
        
        if (distance < 0) {
            this.handleFinished();
            return;
        }
        
        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);
        
        // Update display with Arabic numbers
        if (this.elements.days) this.elements.days.textContent = this.toArabicNumbers(days.toString().padStart(2, '0'));
        if (this.elements.hours) this.elements.hours.textContent = this.toArabicNumbers(hours.toString().padStart(2, '0'));
        if (this.elements.minutes) this.elements.minutes.textContent = this.toArabicNumbers(minutes.toString().padStart(2, '0'));
        if (this.elements.seconds) this.elements.seconds.textContent = this.toArabicNumbers(seconds.toString().padStart(2, '0'));
    }
    
    handleFinished() {
        if (!this.isFinished) {
            this.isFinished = true;
            
            // Update display to show celebration
            if (this.elements.days) this.elements.days.textContent = '٠٠';
            if (this.elements.hours) this.elements.hours.textContent = '٠٠';
            if (this.elements.minutes) this.elements.minutes.textContent = '٠٠';
            if (this.elements.seconds) this.elements.seconds.textContent = '٠٠';
            
            // Add celebration effect
            if (this.elements.timer) {
                this.elements.timer.style.animation = 'rainbow 3s linear infinite';
            }
            
            // Add confetti effect
            this.addConfetti();
        }
    }
    
    addConfetti() {
        // Simple confetti effect
        const confettiColors = ['#5DADE2', '#52C4F0', '#3498DB', '#58D68D', '#F7DC6F'];
        const confettiContainer = document.createElement('div');
        confettiContainer.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1000;
        `;
        document.body.appendChild(confettiContainer);
        
        for (let i = 0; i < 50; i++) {
            setTimeout(() => {
                const confetti = document.createElement('div');
                confetti.style.cssText = `
                    position: absolute;
                    width: 10px;
                    height: 10px;
                    background: ${confettiColors[Math.floor(Math.random() * confettiColors.length)]};
                    left: ${Math.random() * 100}%;
                    animation: confetti-fall 3s linear forwards;
                    border-radius: ${Math.random() > 0.5 ? '50%' : '0'};
                `;
                confettiContainer.appendChild(confetti);
                
                setTimeout(() => confetti.remove(), 3000);
            }, i * 100);
        }
        
        // Remove container after animation
        setTimeout(() => confettiContainer.remove(), 8000);
    }
    
    startTimer() {
        this.updateCountdown();
        setInterval(() => {
            this.updateCountdown();
        }, 1000);
    }
}

// Add required animations CSS if not already present
function addCountdownAnimations() {
    // Check if styles are already added
    if (document.getElementById('countdown-animations')) return;
    
    const style = document.createElement('style');
    style.id = 'countdown-animations';
    style.textContent = `
        @keyframes confetti-fall {
            0% {
                transform: translateY(-100vh) rotate(0deg);
                opacity: 1;
            }
            100% {
                transform: translateY(100vh) rotate(720deg);
                opacity: 0;
            }
        }
        
        @keyframes rainbow {
            0% { filter: hue-rotate(0deg); }
            100% { filter: hue-rotate(360deg); }
        }
    `;
    document.head.appendChild(style);
}

// Initialize countdown for different pages
function initializeCountdown() {
    addCountdownAnimations();
    
    // Check which page we're on and initialize appropriate countdown
    if (document.getElementById('mainCountdownTimer')) {
        // Main page countdown
        new CountdownTimer({
            days: 'mainDays',
            hours: 'mainHours',
            minutes: 'mainMinutes',
            seconds: 'mainSeconds',
            timer: 'mainCountdownTimer'
        });
    }
    
    if (document.getElementById('compactCountdownTimer')) {
        // Map page countdown
        new CountdownTimer({
            days: 'compactDays',
            hours: 'compactHours',
            minutes: 'compactMinutes',
            seconds: 'compactSeconds',
            timer: 'compactCountdownTimer'
        });
    }
}

// Auto-initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeCountdown);
} else {
    initializeCountdown();
}
