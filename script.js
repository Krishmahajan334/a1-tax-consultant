document.addEventListener('DOMContentLoaded', () => {
    // Mobile Menu Toggle
    const menuBtn = document.querySelector('.mobile-menu-btn');
    const navLinks = document.querySelector('.nav-links');

    if (menuBtn) {
        menuBtn.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            
            // Icon transition
            const icon = menuBtn.querySelector('i');
            if (navLinks.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-times');
            } else {
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });
    }

    // Smooth Scroll for Anchor Links (if any)
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
                // Close mobile menu if open
                if(navLinks.classList.contains('active')) {
                    navLinks.classList.remove('active');
                    menuBtn.querySelector('i').classList.remove('fa-times');
                    menuBtn.querySelector('i').classList.add('fa-bars');
                }
            }
        });
    });

    // Scroll Animation Observer
    const observerOptions = {
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-up');
                observer.unobserve(entry.target); // Only animate once
            }
        });
    }, observerOptions);

    // Elements to animate
    document.querySelectorAll('.service-card, .section-title, .features-text, .features-img').forEach(el => {
        observer.observe(el);
    });

    // --- Stats Counter Animation ---
    const statsSection = document.querySelector('.stats-section');
    const counters = document.querySelectorAll('.stat-number');
    let started = false; // Function started ? No

    if (statsSection) {
        const statsObserver = new IntersectionObserver((entries) => {
            if (entries[0].isIntersecting && !started) {
                counters.forEach(counter => {
                    const target = +counter.getAttribute('data-target');
                    const suffix = counter.getAttribute('data-suffix') || "+"; // Default to + if not specified
                    const duration = 2000; // 2 seconds
                    const increment = target / (duration / 16); // 60fps

                    let current = 0;
                    const updateCounter = () => {
                        current += increment;
                        if (current < target) {
                            counter.innerText = Math.ceil(current) + suffix;
                            requestAnimationFrame(updateCounter);
                        } else {
                            counter.innerText = target + suffix;
                        }
                    };
                    updateCounter();
                });
                started = true;
            }
        });
        statsObserver.observe(statsSection);
    }

    // --- Service Prompt Logic ---
    const promptModal = document.getElementById('service-prompt');
    const promptService = document.getElementById('prompt-service-name');
    const promptLink = document.getElementById('prompt-whatsapp-link');
    const closePrompt = document.querySelector('.close-prompt');
    
    // Services map
    const serviceMap = {
        'FSSAI License': 'FSSAI License',
        'GST Returns & Filing': 'GST Filing',
        'Income Tax Returns (ITR)': 'ITR Filing',
        'Company Incorporation': 'Company Registration',
        'PAN & DSC Services': 'PAN/DSC',
        'MSME / Udyam Registration': 'MSME Registration',
        'Trademark Registration': 'Trademark',
        'Shop & Establishment': 'Shop License',
        'GEM Registration': 'GEM Registration',
        'LEI Code Registration': 'LEI Code',
        'Busy Accounting Software': 'Accounting'
    };

    if (promptModal) {
        // Close button logic
        closePrompt.addEventListener('click', () => {
            promptModal.style.display = 'none';
        });

        // Observer for Service Cards
        const cardObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const card = entry.target;
                    const serviceTitle = card.querySelector('h3').innerText;
                    
                    if (serviceMap[serviceTitle]) {
                        // Update prompt content
                        promptService.innerText = serviceMap[serviceTitle];
                        promptLink.href = `https://wa.me/917889696306?text=I'm interested in ${serviceMap[serviceTitle]}`;
                        
                        // Show prompt with a slight delay
                        if (promptModal.style.display === 'none') {
                            setTimeout(() => {
                                promptModal.style.display = 'block';
                            }, 1500); // 1.5s delay to confirm user interest
                        }
                    }
                }
            });
        }, { threshold: 0.6 }); // Trigger when 60% of card is visible

        document.querySelectorAll('.service-card').forEach(card => {
            cardObserver.observe(card);
        });
    }

    // --- Republic Day Theme (Auto-Expiry) ---
    const today = new Date();
    const expiryDate = new Date('2026-01-27T00:00:00'); // Expires at start of Jan 27

    if (today < expiryDate) {
        document.body.classList.add('republic-day-theme');
        console.log("Jai Hind! Republic Day Theme Active 🇮🇳");

        // Static Injection into Hero Section
        const heroSection = document.querySelector('.hero');
        if (heroSection) {
            const rdContainer = document.createElement('div');
            rdContainer.className = 'rd-hero-container';
            
            const img = document.createElement('img');
            img.src = 'republic_day_wish.png';
            img.alt = 'Happy Republic Day';
            img.className = 'rd-hero-img';
            
            rdContainer.appendChild(img);
            
            // Insert at the beginning of hero content
            heroSection.prepend(rdContainer);
        }
    }
});
