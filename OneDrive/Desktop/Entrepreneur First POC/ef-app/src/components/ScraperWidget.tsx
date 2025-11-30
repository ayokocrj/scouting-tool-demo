import React from 'react';

interface ScraperWidgetProps {
    isScanning: boolean;
    onScan: () => void;
    logs?: string[];
}

export const ScraperWidget = ({ isScanning, onScan, logs = [] }: ScraperWidgetProps) => {
    return (
        <div className="bg-[#5400FF] text-[rgb(223,234,234)] p-6 md:p-8 sharp-edge relative overflow-hidden border-4 border-[rgb(29,0,64)] shadow-[10px_10px_0px_rgb(29,0,64)]">
            <div className="relative z-10 grid grid-cols-1 md:grid-cols-2 gap-8 items-center">
                <div>
                    <h3 className="font-serif-main text-[90px] text-[rgb(255,116,72)] mb-4 leading-[0.85] tracking-tight">
                        TALENT <br /><span className="italic text-[rgb(223,234,234)] font-serif-main">SCOUT</span>
                    </h3>
                    <p className="opacity-90 max-w-sm mb-8 font-sans-display text-[21px] leading-relaxed border-l-2 border-[rgb(255,116,72)] pl-4 text-[rgb(223,234,234)]">
                        We turn exceptional individuals into funded founders. Use our matching engine to find your co-founder.
                    </p>

                    <div className="flex gap-4 items-center">
                        <button
                            onClick={onScan}
                            disabled={isScanning}
                            className="bg-[rgb(255,116,72)] text-[rgb(223,234,234)] px-8 py-4 font-bold uppercase tracking-widest hover:bg-[rgb(223,234,234)] hover:text-[rgb(255,116,72)] transition-colors sharp-edge disabled:opacity-50 disabled:cursor-not-allowed border-2 border-[rgb(223,234,234)]"
                        >
                            {isScanning ? 'SCANNING...' : 'RUN SEARCH'}
                        </button>
                        <div className="text-xs font-mono-code tracking-widest opacity-60">
                            [ SOURCE: APIFY ]
                        </div>
                    </div>
                </div>

                {/* Terminal Area */}
                <div className="bg-black p-4 h-40 font-mono-code text-xs overflow-y-auto border-2 border-[rgb(223,234,234)] sharp-edge">
                    {/* System Logs */}
                    <div className="font-mono-code text-xs h-32 overflow-y-auto p-2 border border-[#333] bg-[#0a0a0a]">
                        {logs.length === 0 ? (
                            <div className="text-gray-400 italic">// System ready. Waiting for command...</div>
                        ) : (
                            logs.map((log, i) => (
                                <div key={i} className="mb-1 text-white/80">
                                    <span className="text-[#FF5500]">&gt;</span> {log}
                                </div>
                            ))
                        )}
                        {isScanning && (
                            <div className="animate-pulse text-[#FF5500]">_</div>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};
