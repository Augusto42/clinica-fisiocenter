/* ==========================================================================
   Interactive JavaScript - Clínica Fisiocenter (Conselheiro Pena - MG)
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {

    // 1. Header Scroll Effect
    const header = document.getElementById('header');
    
    const handleScroll = () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    };
    
    window.addEventListener('scroll', handleScroll);
    handleScroll(); // Check initially


    // 2. Mobile Menu Toggle
    const mobileToggle = document.getElementById('mobile-toggle');
    const navMenu = document.getElementById('nav-menu');
    const navLinks = document.querySelectorAll('.nav-link');

    const toggleMenu = () => {
        mobileToggle.classList.toggle('open');
        navMenu.classList.toggle('open');
        document.body.classList.toggle('menu-active'); // Prevent body scroll when menu open
    };

    mobileToggle.addEventListener('click', toggleMenu);

    // Close menu when clicking a nav link
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (navMenu.classList.contains('open')) {
                toggleMenu();
            }
        });
    });


    // 3. Navigation Active Link Tracker on Scroll
    const sections = document.querySelectorAll('section[id]');
    
    const trackActiveSection = () => {
        const scrollY = window.pageYOffset;
        
        sections.forEach(current => {
            const sectionHeight = current.offsetHeight;
            const sectionTop = current.offsetTop - 120; // Offset for sticky header
            const sectionId = current.getAttribute('id');
            const targetLink = document.querySelector(`.nav-list a[href*=${sectionId}]`);
            
            if (targetLink) {
                if (scrollY > sectionTop && scrollY <= sectionTop + sectionHeight) {
                    navLinks.forEach(link => link.classList.remove('active'));
                    targetLink.classList.add('active');
                } else {
                    targetLink.classList.remove('active');
                }
            }
        });
    };
    
    window.addEventListener('scroll', trackActiveSection);


    // 4. Testimonials Carousel
    const carousel = document.getElementById('testimonials-carousel');
    const cards = carousel.querySelectorAll('.testimonial-card');
    const dotsContainer = document.getElementById('carousel-dots');
    let currentIndex = 0;
    let autoplayInterval;

    // Create dot indicators
    cards.forEach((_, index) => {
        const dot = document.createElement('div');
        dot.classList.add('carousel-dot');
        if (index === 0) dot.classList.add('active');
        dot.addEventListener('click', () => {
            goToSlide(index);
            resetAutoplay();
        });
        dotsContainer.appendChild(dot);
    });

    const dots = dotsContainer.querySelectorAll('.carousel-dot');

    const goToSlide = (index) => {
        currentIndex = index;
        // Move carousel
        carousel.style.transform = `translateX(-${currentIndex * 100}%)`;
        
        // Update dots
        dots.forEach(dot => dot.classList.remove('active'));
        dots[currentIndex].classList.add('active');
    };

    const nextSlide = () => {
        let next = currentIndex + 1;
        if (next >= cards.length) {
            next = 0;
        }
        goToSlide(next);
    };

    const startAutoplay = () => {
        autoplayInterval = setInterval(nextSlide, 6000); // Transitions every 6s
    };

    const resetAutoplay = () => {
        clearInterval(autoplayInterval);
        startAutoplay();
    };

    startAutoplay();


    // 5. FAQ Accordion
    const faqQuestions = document.querySelectorAll('.faq-question');

    faqQuestions.forEach(question => {
        question.addEventListener('click', () => {
            const faqItem = question.parentElement;
            const answer = faqItem.querySelector('.faq-answer');
            const isActive = faqItem.classList.contains('active');

            // Close all items
            document.querySelectorAll('.faq-item').forEach(item => {
                item.classList.remove('active');
                item.querySelector('.faq-answer').style.maxHeight = null;
            });

            // If it wasn't active, open it
            if (!isActive) {
                faqItem.classList.add('active');
                answer.style.maxHeight = answer.scrollHeight + 'px';
            }
        });
    });


    // 6. WhatsApp Message Generator & Form Handling
    const bookingForm = document.getElementById('whatsapp-generator-form');
    const clinicPhoneNumber = '553332613616'; // 33 3261-3616 with BR prefix

    bookingForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        const clientName = document.getElementById('client-name').value.trim();
        const serviceSelected = document.getElementById('select-service').value;
        const turnPreferred = document.getElementById('select-turn').value;
        const extraNotes = document.getElementById('extra-notes').value.trim();

        // Build the personalized text message
        let messageText = `Olá! Meu nome é *${clientName}*.\n\n`;
        messageText += `Gostaria de solicitar o agendamento de uma consulta/aula para o serviço de *${serviceSelected}*.\n`;
        messageText += `Minha preferência de atendimento é no turno da *${turnPreferred}*.\n`;
        
        if (extraNotes !== '') {
            messageText += `\n*Detalhes adicionais sobre o meu caso:*\n"${extraNotes}"`;
        }

        // URL encode the message text
        const encodedText = encodeURIComponent(messageText);
        
        // Construct the WhatsApp URL
        const whatsappUrl = `https://wa.me/${clinicPhoneNumber}?text=${encodedText}`;

        // Redirect to WhatsApp (new tab/window)
        window.open(whatsappUrl, '_blank');
    });


    // 7. Auto-fill Service in Form on Clicking "Agendar" inside Service Card
    const serviceLinks = document.querySelectorAll('.service-link');
    const serviceSelector = document.getElementById('select-service');

    serviceLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            const serviceName = link.getAttribute('data-service');
            
            if (serviceName && serviceSelector) {
                // Set the value in the dropdown
                serviceSelector.value = serviceName;
            }
        });
    });


    // 8. Reveal on Scroll Animation (Intersection Observer)
    const revealElements = [
        ...document.querySelectorAll('.service-card'),
        ...document.querySelectorAll('.about-content'),
        ...document.querySelectorAll('.about-image-wrapper'),
        ...document.querySelectorAll('.differentials-content'),
        ...document.querySelectorAll('.differentials-image-wrapper'),
        ...document.querySelectorAll('.booking-card'),
        ...document.querySelectorAll('.booking-info'),
        ...document.querySelectorAll('.contact-info-card'),
        ...document.querySelectorAll('.contact-map-mockup'),
        ...document.querySelectorAll('.stat-card')
    ];

    // CSS styling styles for transition effects
    revealElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.8s cubic-bezier(0.4, 0, 0.2, 1), transform 0.8s cubic-bezier(0.4, 0, 0.2, 1)';
    });

    const observerOptions = {
        root: null, // viewport
        threshold: 0.1, // trigger when 10% is visible
        rootMargin: '0px 0px -50px 0px'
    };

    const revealCallback = (entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                observer.unobserve(entry.target); // Stop observing after reveal
            }
        });
    };

    const observer = new IntersectionObserver(revealCallback, observerOptions);
    revealElements.forEach(el => observer.observe(el));

});
