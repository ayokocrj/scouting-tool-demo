import os

path = r"c:\Users\caryl\.gemini\antigravity\scratch\index.html"

with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Keep lines 0-921 (indices 0-921, which is lines 1-922)
# Line 922 in the file (index 921) is "        </div>" which closes the Academy container.
# We want to keep that.
# So we slice lines[:922].

new_content = """    </section>

    <!-- Section: Booking (Cal.com) -->
    <section class="py-32 bg-[var(--bg)] border-t border-[var(--border)]">
        <div class="max-w-4xl mx-auto px-6 text-center">
            <h2 class="text-xs font-bold uppercase text-[var(--accent)] mb-8">[ FREE AI CALL ]</h2>
            
            <!-- Vocal Agent Placeholder -->
            <div id="vocal-agent-root" class="py-8"></div>

            <h3 class="text-4xl md:text-5xl font-serif-display text-white mb-8">Architect Your Automation</h3>
            <p class="text-[var(--text-muted)] mb-12 max-w-xl mx-auto">
                Book a 30-minute audit to review your current search stack and identify high-leverage automation
                opportunities.
            </p>
            <div class="flex justify-center">
                <a href="https://cal.com/carylobam/30min" target="_blank"
                    class="inline-flex items-center gap-3 bg-[var(--accent)] text-[#020408] font-bold uppercase tracking-widest text-sm px-8 py-4 hover:bg-white hover:scale-105 transition-all duration-300 brutalist-box border-0">
                    <i data-lucide="calendar" class="w-4 h-4"></i> Book Strategy Call
                </a>
            </div>
        </div>
    </section>

    <!-- Footer: The Close -->
    <footer id="audit" class="bg-[var(--panel)] py-32 relative overflow-hidden">
        <!-- Marquee -->
        <div
            class="marquee-container border-t border-b border-[var(--accent)] bg-[var(--accent)]/10 text-[var(--accent)] py-3 mb-24 rotate-1 absolute top-12 left-0 w-[120%] -translate-x-4 z-0">
            <div class="marquee-content font-bold uppercase text-xs tracking-widest">
                System_Ready // Deploy_Infrastructure // Bypass_Brokers // Automate_Outreach // System_Ready //
                Deploy_Infrastructure // Bypass_Brokers // Automate_Outreach //
            </div>
        </div>
        <div class="max-w-2xl mx-auto px-6 text-center relative z-10 mt-12">
            <h2 class="text-5xl md:text-7xl font-serif-display mb-12 text-white">
                Don't be a<br>Generic Buyer.
            </h2>

            <!-- Loom Video Embed -->
            <div class="relative w-full aspect-video mb-16 rounded-lg overflow-hidden border border-[var(--border)] shadow-2xl bg-[var(--panel)]">
                <iframe src="https://www.loom.com/embed/f2e6c5c27ed94555b29412afd3e53e8e?hide_owner=true&hide_share=true&hide_title=true&hideEmbedTopBar=true" 
                    frameborder="0" 
                    webkitallowfullscreen 
                    mozallowfullscreen 
                    allowfullscreen 
                    class="absolute top-0 left-0 w-full h-full">
                </iframe>
            </div>

            <a href="mailto:contact@carylobam.com"
                class="inline-block bg-[var(--accent)] text-[#020408] font-bold uppercase tracking-widest text-sm px-12 py-6 hover:bg-white hover:scale-105 transition-all duration-300 brutalist-box border-0">
                Deploy My System
            </a>
            <div
                class="mt-24 flex justify-between text-[10px] uppercase text-[var(--text-muted)] border-t border-[var(--border)] pt-4 font-mono">
                <div>© 2025 Caryl Obam</div>
                <div class="flex gap-6">
                    <a href="#" class="hover:text-white">LinkedIn</a>
                    <a href="#" class="hover:text-white">Searchfunder</a>
                    <a href="#" class="hover:text-white">Email</a>
                </div>
            </div>
        </div>
    </footer>

    <script>
        // GSAP Animations
        gsap.registerPlugin(ScrollTrigger);

        // Reveal elements
        const revealElements = document.querySelectorAll('.brutalist-box, h1, h2, h3, p, li');

        revealElements.forEach(el => {
            gsap.fromTo(el, {
                y: 20,
                opacity: 0
            }, {
                y: 0,
                opacity: 1,
                duration: 0.8,
                ease: "power2.out",
                scrollTrigger: {
                    trigger: el,
                    start: "top 90%",
                }
            });
        });

        // Smooth Parallax for Grid
        window.addEventListener('scroll', () => {
            const scrolled = window.pageYOffset;
            document.querySelector('.technical-grid').style.transform = `translateY(${scrolled * 0.5}px)`;
        });

        // Initialize Icons
        lucide.createIcons();
    </script>
    
    <!-- Vocal Agent Scripts -->
    <script type="importmap">
    {
      "imports": {
        "@google/genai": "https://aistudiocdn.com/@google/genai@^1.30.0"
      }
    }
    </script>
    <script type="module" src="js/vocal-agent.js"></script>
</body>
</html>
"""

new_lines = lines[:922]
new_lines.append(new_content)

with open(path, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)
print("File restored and updated with Vocal Agent scripts successfully.")
