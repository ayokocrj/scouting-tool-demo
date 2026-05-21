import React, { useEffect, useRef, ReactNode } from 'react';
import { motion } from 'motion/react';
import { 
  Shield, 
  Cpu, 
  Database, 
  ArrowRight, 
  CheckCircle2, 
  ChevronRight,
  Zap,
  Target,
  Bot,
  Layers,
  Sparkles,
  Settings,
  Clock,
  ExternalLink,
  Users,
  Briefcase,
  FileText,
  TrendingUp,
  BarChart4
} from 'lucide-react';

// --- Mermaid Component ---
const Mermaid = ({ chart }: { chart: string }) => {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (ref.current && (window as any).mermaid) {
      ref.current.removeAttribute('data-processed');
      try {
        (window as any).mermaid.contentLoaded();
      } catch (e) {
        console.error("Mermaid error:", e);
      }
    }
  }, [chart]);

  return (
    <div className="mermaid-container">
      <div ref={ref} className="mermaid flex justify-center">
        {chart}
      </div>
    </div>
  );
};

// --- Sub-components ---

const Logo = () => (
  <div className="flex items-center gap-3">
    <div className="bg-chasr-purple p-2.5 rounded-sm">
      <img 
        src="https://firebasestorage.googleapis.com/v0/b/clara-832d2.appspot.com/o/image-assets%2F7aebc782-db87-48e9-aaf8-efab6635dc15?alt=media&token=866e41b3-6f40-4591-9c17-64fcd92c3a50" 
        alt="Chasr Logo" 
        className="h-6 w-auto" 
      />
    </div>
  </div>
);

const SectionLabel = ({ children }: { children: ReactNode }) => (
  <div className="flex items-center gap-2 mb-4">
    <div className="w-8 h-px bg-chasr-purple"></div>
    <span className="text-[10px] font-bold uppercase tracking-[0.4em] text-chasr-purple">
      {children}
    </span>
  </div>
);

const AssetLink = ({ title, type, href = "#" }: { title: string, type: string, href?: string }) => (
  <a 
    href={href} 
    className="group flex flex-col p-6 bg-white border border-slate-100 hover:border-chasr-purple/30 transition-all duration-300"
  >
    <div className="flex justify-between items-start mb-4">
      <span className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">{type}</span>
      <ExternalLink className="w-3 h-3 text-slate-300 group-hover:text-chasr-purple transition-colors" />
    </div>
    <h4 className="text-lg font-display font-bold text-slate-900 group-hover:text-chasr-purple transition-colors">{title}</h4>
  </a>
);

// --- Main Page ---

export default function App() {
  return (
    <div className="min-h-screen bg-[#FCFCFC] font-sans text-slate-900 selection:bg-chasr-purple selection:text-white">
      
      {/* Institutional Top Bar */}
      <header className="sticky top-0 w-full z-50 bg-white/90 backdrop-blur-md border-b border-slate-100 h-20">
        <div className="max-w-7xl mx-auto px-6 h-full flex items-center justify-between">
          <Logo />
          <nav className="hidden md:flex items-center gap-12">
            {['Executive Summary', 'Operational Assets', 'Architecture', 'Roadmap'].map((item) => (
              <a 
                key={item} 
                href={`#${item.toLowerCase().replace(' ', '-')}`} 
                className="text-[10px] font-bold uppercase tracking-[0.2em] text-slate-500 hover:text-chasr-purple transition-colors"
              >
                {item}
              </a>
            ))}
          </nav>
        </div>
      </header>

      <main>
        {/* Title Section */}
        <section className="pt-32 pb-20 px-6 border-b border-slate-100">
          <div className="max-w-4xl mx-auto">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
            >
              <div className="mb-10 inline-block px-3 py-1 border border-chasr-purple/20 bg-chasr-purple/5 text-chasr-purple text-[10px] font-black uppercase tracking-[0.3em]">
                Strictly Confidential / Internal Use Only
              </div>
              <h1 className="text-6xl md:text-8xl font-display font-black text-slate-900 mb-12 leading-[1.05] tracking-tight">
                UGC Architecture & <br />
                <span className="italic font-normal">Intelligence Hub.</span>
              </h1>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
                <p className="text-xl text-slate-500 leading-relaxed font-light">
                  Plan directeur pour l'automatisation du pipeline de contenu organique de Chasr, intégrant des agents d'IA décisionnels et une infrastructure scalable.
                </p>
                <div className="flex flex-col justify-end">
                  <div className="flex items-center gap-4 border-t border-slate-200 pt-6">
                    <span className="text-[10px] font-bold uppercase tracking-widest text-slate-400">Date d'émission</span>
                    <span className="text-sm font-bold text-slate-900">15 Mai 2026</span>
                    <div className="w-1 h-8 bg-slate-100" />
                    <span className="text-sm font-bold text-slate-900 uppercase">Version 1.0</span>
                  </div>
                </div>
              </div>
            </motion.div>
          </div>
        </section>

        {/* Client & Objectives */}
        <section id="executive-summary" className="py-24 px-6 border-b border-slate-100">
          <div className="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-20">
            <div className="lg:col-span-4">
              <SectionLabel>Le Client</SectionLabel>
              <h2 className="text-4xl font-display font-bold mb-6 italic">Chasr Intelligence</h2>
              <p className="text-slate-500 leading-relaxed mb-8">
                Production UGC à haute vélocité. Le besoin critique est la réduction du coût marginal de création tout en augmentant la qualité créative.
              </p>
              <div className="p-8 bg-chasr-purple text-white">
                <Target className="w-8 h-8 mb-4 opacity-50" />
                <h4 className="text-xl font-display font-bold mb-4 italic">Objectif Central</h4>
                <p className="text-sm text-slate-300 leading-relaxed">
                  Passer d'une production artisanale à un flux industriel déterministe utilisant Gemini API pour le scripting créatif.
                </p>
              </div>
            </div>

            <div className="lg:col-span-8 flex flex-col justify-center">
              <SectionLabel>Synthèse de la Mission</SectionLabel>
              <h3 className="text-3xl font-display font-bold text-slate-900 mb-10 leading-snug">
                "Nous avons construit un moteur qui ne se contente pas d'écrire, mais qui critique et affine sa propre production jusqu'à atteindre un standard de rétention maximal."
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-8 border-t border-slate-100 pt-10">
                <div>
                  <h5 className="text-[10px] font-black uppercase tracking-[0.2em] text-chasr-purple mb-4">Ingénierie</h5>
                  <p className="text-sm text-slate-500 leading-relaxed">Déploiement d'une infrastructure Docker & n8n pour orchestrer les flux.</p>
                </div>
                <div>
                  <h5 className="text-[10px] font-black uppercase tracking-[0.2em] text-chasr-purple mb-4">Prompting</h5>
                  <p className="text-sm text-slate-500 leading-relaxed">Création d'un système multi-agents : Analyste, Rédacteur et Critique.</p>
                </div>
                <div>
                  <h5 className="text-[10px] font-black uppercase tracking-[0.2em] text-chasr-purple mb-4">Data CRM</h5>
                  <p className="text-sm text-slate-500 leading-relaxed">Liaison bidirectionnelle entre Notion et les agents pour le monitoring.</p>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Assets Section */}
        <section id="operational-assets" className="py-24 px-6 bg-slate-50/50">
          <div className="max-w-6xl mx-auto">
            <div className="flex flex-col md:flex-row md:items-end justify-between mb-16 gap-8">
              <div className="max-w-xl">
                <SectionLabel>Dossier de Livrables</SectionLabel>
                <h2 className="text-5xl font-display font-bold text-slate-900 tracking-tight">Actifs Opérationnels</h2>
              </div>
              <p className="text-slate-400 text-sm font-medium italic underline underline-offset-8">100% Déployés & Fonctionnels</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-y-12 gap-x-8">
              <div className="space-y-4">
                <div className="h-0.5 bg-slate-200 w-full mb-8"></div>
                <h5 className="text-[10px] font-bold uppercase tracking-[0.3em] text-slate-400">Système & Infra</h5>
                <AssetLink title="DFD Architecture Globale" type="Architecture" />
                <AssetLink title="Docker Compose Stack" type="DevOps" />
                <AssetLink title="Pipeline n8n V1.0" type="Workflow" />
              </div>
              <div className="space-y-4">
                <div className="h-0.5 bg-chasr-purple w-full mb-8"></div>
                <h5 className="text-[10px] font-bold uppercase tracking-[0.3em] text-chasr-purple">Intelligence Créative</h5>
                <AssetLink title="Gemini Multi-Agent Prompts" type="AI Strategy" />
                <AssetLink title="Critique Loop Logic" type="Fine-tuning" />
                <AssetLink title="Brief Ingestion Framework" type="Logic" />
              </div>
              <div className="space-y-4">
                <div className="h-0.5 bg-slate-200 w-full mb-8"></div>
                <h5 className="text-[10px] font-bold uppercase tracking-[0.3em] text-slate-400">Documentation & SOP</h5>
                <AssetLink title="User Manual (SOP)" type="Operational" />
                <AssetLink title="Notion CRM Schema" type="Database" />
                <AssetLink title="Kickoff Deliverable Kit" type="Admin" />
              </div>
            </div>
          </div>
        </section>

        {/* Diagrams Section */}
        <section id="architecture" className="py-24 px-6">
          <div className="max-w-6xl mx-auto">
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-20">
              <div className="lg:col-span-4">
                <div className="sticky top-40">
                  <SectionLabel>Architecture</SectionLabel>
                  <h2 className="text-5xl font-display font-bold text-slate-900 mb-8 italic">Le Moteur.</h2>
                  <p className="text-lg text-slate-500 leading-relaxed mb-10 font-light">
                    Visualisation rigoureuse des flux de données et de la logique décisionnelle de l'intelligence artificielle.
                  </p>
                  <ul className="space-y-6">
                    <li className="flex items-center gap-4 text-sm font-bold text-slate-400 group cursor-pointer hover:text-chasr-purple transition-colors">
                      <div className="w-1.5 h-1.5 rounded-full bg-chasr-purple" />
                      FLUX D'INGESTION PRÉ-TRAITEMENT
                    </li>
                    <li className="flex items-center gap-4 text-sm font-bold text-slate-400 group cursor-pointer hover:text-chasr-purple transition-colors">
                      <div className="w-1.5 h-1.5 rounded-full bg-slate-200" />
                      LOGIQUE DU SELF-REFINE LOOP
                    </li>
                    <li className="flex items-center gap-4 text-sm font-bold text-slate-400 group cursor-pointer hover:text-chasr-purple transition-colors">
                      <div className="w-1.5 h-1.5 rounded-full bg-slate-200" />
                      RELATIONS DES DONNÉES CRM
                    </li>
                  </ul>
                </div>
              </div>

              <div className="lg:col-span-8">
                <div className="mb-20">
                  <h4 className="text-xs font-bold uppercase tracking-widest text-slate-300 mb-6 underline underline-offset-4 decoration-chasr-purple/30">Figure 01: Global Pipeline Logic</h4>
                  <Mermaid chart={`
                    flowchart TD
                        A((HTTP Request)) --> B[1.0 Ingestion Engine]
                        B --> C[2.0 Creative Analysis]
                        C --> D{Refine Loop}
                        D --> E[3.0 Script Drafting]
                        E --> F[4.0 AI Validation]
                        F -- "re-run" --> D
                        F -- "validated" --> G[5.0 Notion Sync]
                        G --> H[(Database)]
                  `} />
                </div>

                <div>
                  <h4 className="text-xs font-bold uppercase tracking-widest text-slate-300 mb-6 underline underline-offset-4 decoration-chasr-purple/30">Figure 02: Multi-Agent Sequence</h4>
                  <Mermaid chart={`
                    sequenceDiagram
                        participant n as Orchestrator
                        participant a as Analyst Agent
                        participant w as Writer Agent
                        participant c as Critic Agent
                        
                        n->>a: Process Brief & Trends
                        a-->>w: Provide Hooks & Angles
                        loop Feedback Optimization
                            w->>c: Submit Draft
                            c-->>w: Scoring & Feedback
                        end
                        w-->>n: Delivery VDEF
                  `} />
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Roadmap Section */}
        <section id="roadmap" className="py-24 px-6 bg-[#1d0449] text-white">
          <div className="max-w-6xl mx-auto">
            <div className="mb-20">
              <span className="text-[10px] font-bold uppercase tracking-[0.5em] text-blue-300 mb-6 block">Vision Stratégique</span>
              <h2 className="text-6xl font-display font-bold leading-tight italic">Prochaines Étapes : <br />Le Futur de la Production.</h2>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-20">
              <div className="space-y-12">
                <div className="border-l border-blue-300/30 pl-10 relative">
                  <div className="absolute left-[-4px] top-0 w-2 h-2 rounded-full bg-blue-300" />
                  <h4 className="text-xl font-display font-bold mb-4">Phase 02: Spécialisation des Canaux</h4>
                  <p className="text-slate-400 leading-relaxed font-light">
                    Entraînement des agents sur des datasets spécifiques par plateforme (Shorts vs Reels vs TikTok) pour optimiser les débuts de vidéo (Watch Time).
                  </p>
                </div>
                <div className="border-l border-blue-300/30 pl-10 relative opacity-40">
                  <h4 className="text-xl font-display font-bold mb-4">Phase 03: Text-to-Video Integration</h4>
                  <p className="text-slate-400 leading-relaxed font-light">
                    Génération automatique de storyboards visuels via des modèles d'IA générative d'images pour assister encore plus les créateurs.
                  </p>
                </div>
                <div className="border-l border-blue-300/30 pl-10 relative opacity-40">
                  <h4 className="text-xl font-display font-bold mb-4">Phase 04: Loop de Performance Réelle</h4>
                  <p className="text-slate-400 leading-relaxed font-light">
                    Réinjection des données de performance TikTok (vues, retention) directement dans le "Critique Agent" pour un apprentissage continu.
                  </p>
                </div>
              </div>

              <div className="flex flex-col justify-between">
                <div className="p-12 bg-white/5 border border-white/10 rounded-sm">
                  <Sparkles className="w-8 h-8 text-blue-300 mb-8" />
                  <h4 className="text-3xl font-display font-bold mb-6 italic">Scaling Horizon</h4>
                  <p className="text-lg text-slate-300 leading-relaxed font-light mb-10">
                    L'architecture actuelle est conçue pour supporter une charge de 500+ scripts mensuels sans augmentation des coûts de serveur ou de maintenance.
                  </p>
                  <div className="grid grid-cols-2 gap-8 text-center border-t border-white/10 pt-10">
                    <div>
                      <div className="text-4xl font-display font-bold text-blue-300 italic mb-2">x10</div>
                      <div className="text-[10px] font-bold uppercase tracking-widest text-slate-500">Capacité de Volume</div>
                    </div>
                    <div>
                      <div className="text-4xl font-display font-bold text-blue-300 italic mb-2">-85%</div>
                      <div className="text-[10px] font-bold uppercase tracking-widest text-slate-500">Temps de Rédaction</div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Value Metrics Footer */}
        <section className="py-24 px-6 border-t border-slate-100">
          <div className="max-w-4xl mx-auto text-center">
            <SectionLabel>Valeur Auditée</SectionLabel>
            <div className="flex flex-wrap justify-center gap-16 md:gap-32 mb-16">
              <div className="text-center">
                <div className="text-6xl font-display font-black text-slate-900 mb-2 italic">13h</div>
                <div className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">Expert Ingénierie</div>
              </div>
              <div className="text-center">
                <div className="text-6xl font-display font-black text-slate-900 mb-2 italic">100%</div>
                <div className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">Asset Ownership</div>
              </div>
              <div className="text-center">
                <div className="text-6xl font-display font-black text-slate-900 mb-2 italic">∞</div>
                <div className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">Scalability Potential</div>
              </div>
            </div>
            <p className="text-slate-400 text-sm italic font-light">
              Délivré par Caryl Obam NGO'O — Fractional AI Engineer
            </p>
          </div>
        </section>
      </main>

      <footer className="py-20 px-6 bg-white border-t border-slate-100">
        <div className="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center gap-10">
          <Logo />
          <div className="flex flex-col md:items-end">
            <p className="text-[10px] font-bold text-slate-400 uppercase tracking-[0.3em] mb-2">&copy; 2026 Chasr Intelligence Architecture</p>
            <p className="text-xs font-display italic text-slate-900">Built for the future of organicity.</p>
          </div>
        </div>
      </footer>

    </div>
  );
}
