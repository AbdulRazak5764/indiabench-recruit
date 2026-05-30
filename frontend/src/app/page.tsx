import Link from 'next/link';
import { ArrowRight, BrainCircuit, ShieldCheck, Sparkles } from 'lucide-react';

export default function Home() {
  return (
    <main className="min-h-screen flex flex-col items-center justify-center p-6 relative overflow-hidden">
      
      {/* Hero Section */}
      <div className="z-10 max-w-4xl w-full text-center space-y-8 animate-float">
        <div className="inline-flex items-center space-x-2 glass-panel px-4 py-2 rounded-full mb-6 text-sm font-medium border-primary/20">
          <Sparkles className="w-4 h-4 text-secondary" />
          <span>Powered by Neural Contextual Bandit Router</span>
        </div>
        
        <h1 className="text-6xl md:text-8xl font-bold tracking-tighter">
          IndiaResumeBench <br />
          <span className="gradient-text">AI Platform</span>
        </h1>
        
        <p className="text-xl md:text-2xl text-zinc-400 max-w-2xl mx-auto leading-relaxed">
          Enterprise-grade hiring intelligence. Evaluate resumes with Multi-LLM ensemble, Conformal Prediction, and Fairness constraints.
        </p>

        <div className="flex items-center justify-center gap-6 pt-8">
          <Link href="/dashboard" 
            className="group relative inline-flex items-center justify-center px-8 py-4 font-bold text-white transition-all duration-200 bg-primary font-pj rounded-xl focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary hover:bg-primary/90 hover:scale-105">
            Open Recruiter Dashboard
            <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
          </Link>
        </div>
      </div>

      {/* Feature Grid */}
      <div className="z-10 grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl w-full mt-24">
        <div className="glass-panel p-6 space-y-4 hover:border-primary/50 transition-colors">
          <div className="w-12 h-12 rounded-lg bg-primary/20 flex items-center justify-center">
            <BrainCircuit className="w-6 h-6 text-primary" />
          </div>
          <h3 className="text-xl font-semibold">Multi-LLM Routing</h3>
          <p className="text-zinc-400">Dynamically routes between Llama, Gemini, and GPT-4 to optimize cost and accuracy.</p>
        </div>

        <div className="glass-panel p-6 space-y-4 hover:border-secondary/50 transition-colors">
          <div className="w-12 h-12 rounded-lg bg-secondary/20 flex items-center justify-center">
            <ShieldCheck className="w-6 h-6 text-secondary" />
          </div>
          <h3 className="text-xl font-semibold">Conformal Prediction</h3>
          <p className="text-zinc-400">Outputs mathematically guaranteed confidence scores. Low confidence? Routed to Human Review.</p>
        </div>

        <div className="glass-panel p-6 space-y-4 hover:border-primary/50 transition-colors">
          <div className="w-12 h-12 rounded-lg bg-primary/20 flex items-center justify-center">
            <svg className="w-6 h-6 text-primary" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>
          </div>
          <h3 className="text-xl font-semibold">Fairness Layer</h3>
          <p className="text-zinc-400">Enforces Demographic Parity (DPD &lt; 0.006) to ensure unbiased, equitable screening.</p>
        </div>
      </div>
      
    </main>
  );
}
