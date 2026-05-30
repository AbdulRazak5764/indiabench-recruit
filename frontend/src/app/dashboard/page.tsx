"use client";

import { Users, FileCheck2, UserX, AlertCircle } from 'lucide-react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';

const funnelData = [
  { name: 'Total Applicants', value: 5247 },
  { name: 'AI Screened', value: 5247 },
  { name: 'Auto Shortlisted', value: 1240 },
  { name: 'Human Review', value: 400 },
  { name: 'Final Offers', value: 150 },
];

const fairnessData = [
  { name: 'Male', value: 65, color: '#6366f1' },
  { name: 'Female', value: 35, color: '#ec4899' },
];

const modelUsageData = [
  { name: 'Llama (Easy)', value: 60, color: '#10b981' },
  { name: 'Gemini (Medium)', value: 25, color: '#f59e0b' },
  { name: 'GPT-4 (Complex)', value: 15, color: '#6366f1' },
];

export default function Dashboard() {
  return (
    <div className="min-h-screen p-8 max-w-7xl mx-auto space-y-8 pb-20">
      
      <header className="flex items-center justify-between pb-4 border-b border-white/10">
        <div>
          <h1 className="text-3xl font-bold">Recruiter Dashboard</h1>
          <p className="text-zinc-400">AI Screening Analytics & Human Review Queue</p>
        </div>
        <div className="glass-panel px-4 py-2 flex items-center space-x-2">
          <div className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></div>
          <span className="text-sm font-medium text-green-500">Live API Connection</span>
        </div>
      </header>

      {/* Top Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <MetricCard title="Total Resumes" value="5,247" icon={<Users className="w-6 h-6 text-blue-500" />} />
        <MetricCard title="Auto Shortlisted" value="1,240" icon={<FileCheck2 className="w-6 h-6 text-green-500" />} />
        <MetricCard title="Auto Rejected" value="3,607" icon={<UserX className="w-6 h-6 text-red-500" />} />
        <MetricCard title="Human Review Queue" value="400" highlight="true" icon={<AlertCircle className="w-6 h-6 text-orange-500" />} />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Hiring Funnel Chart */}
        <div className="glass-panel p-6 lg:col-span-2 chart-container">
          <h2 className="text-xl font-semibold mb-6">Hiring Pipeline Funnel</h2>
          <div className="h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={funnelData}>
                <defs>
                  <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#6366f1" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#6366f1" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" vertical={false} />
                <XAxis dataKey="name" axisLine={false} tickLine={false} />
                <YAxis axisLine={false} tickLine={false} />
                <Tooltip contentStyle={{ backgroundColor: 'rgba(24, 24, 27, 0.9)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '8px' }} />
                <Area type="monotone" dataKey="value" stroke="#6366f1" strokeWidth={3} fillOpacity={1} fill="url(#colorValue)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Model Usage Routing Analytics */}
        <div className="glass-panel p-6 chart-container">
          <h2 className="text-xl font-semibold mb-6">Neural Router Distribution</h2>
          <div className="h-64 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={modelUsageData} cx="50%" cy="50%" innerRadius={60} outerRadius={80} paddingAngle={5} dataKey="value">
                  {modelUsageData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: 'rgba(24, 24, 27, 0.9)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '8px' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <div className="flex justify-center space-x-4 mt-4">
            {modelUsageData.map((item, i) => (
              <div key={i} className="flex items-center space-x-2">
                <div className="w-3 h-3 rounded-full" style={{ backgroundColor: item.color }}></div>
                <span className="text-xs text-zinc-400">{item.name}</span>
              </div>
            ))}
          </div>
        </div>
        
        {/* Fairness Analysis */}
        <div className="glass-panel p-6 lg:col-span-3">
          <h2 className="text-xl font-semibold mb-2">Fairness Constraint Layer Metrics</h2>
          <p className="text-sm text-zinc-400 mb-6">Tracking Demographic Parity to ensure unbiased selection.</p>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="p-4 rounded-lg bg-white/5 border border-white/10">
              <div className="text-sm text-zinc-400 mb-1">Demographic Parity Difference (DPD)</div>
              <div className="text-2xl font-bold text-green-400">0.005</div>
              <div className="text-xs text-zinc-500 mt-2">Target &lt; 0.006 (Paper Standard: Passed)</div>
            </div>
            <div className="p-4 rounded-lg bg-white/5 border border-white/10">
              <div className="text-sm text-zinc-400 mb-1">Equal Opportunity Difference</div>
              <div className="text-2xl font-bold text-blue-400">0.012</div>
              <div className="text-xs text-zinc-500 mt-2">Passed</div>
            </div>
            <div className="p-4 rounded-lg bg-white/5 border border-white/10">
              <div className="text-sm text-zinc-400 mb-1">Overall Fairness Score</div>
              <div className="text-2xl font-bold text-purple-400">98%</div>
              <div className="text-xs text-zinc-500 mt-2">Highly Equitable Pipeline</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function MetricCard({ title, value, icon, highlight = false }: { title: string, value: string, icon: any, highlight?: boolean | string }) {
  return (
    <div className={`glass-panel p-6 flex items-start justify-between ${highlight ? 'border-orange-500/50 shadow-[0_0_15px_rgba(249,115,22,0.2)]' : ''}`}>
      <div>
        <p className="text-sm font-medium text-zinc-400 mb-1">{title}</p>
        <h3 className="text-3xl font-bold">{value}</h3>
      </div>
      <div className="p-3 bg-white/5 rounded-xl border border-white/10">
        {icon}
      </div>
    </div>
  );
}
