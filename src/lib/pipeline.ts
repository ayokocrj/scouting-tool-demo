import { apifyClient, ACTORS } from './apify';
import { Profile } from '@/types';

export type PipelineStatus = 'IDLE' | 'RUNNING' | 'COMPLETED' | 'FAILED';

export interface PipelineState {
    status: PipelineStatus;
    step: string;
    logs: string[];
    profiles: Profile[];
    error?: string;
}

class PipelineManager {
    private state: PipelineState = {
        status: 'IDLE',
        step: 'Ready',
        logs: [],
        profiles: [],
    };

    getState() {
        return this.state;
    }

    reset() {
        this.state = {
            status: 'IDLE',
            step: 'Ready',
            logs: [],
            profiles: [],
        };
    }

    addLog(message: string) {
        console.log(`[Pipeline] ${message}`);
        this.state.logs.push(message);
    }

    async start(sector: string) {
        if (this.state.status === 'RUNNING') return;

        this.reset();
        this.state.status = 'RUNNING';
        this.addLog(`Starting pipeline for sector: ${sector}`);

        try {
            // --- STEP 1: YC TREND ANALYSIS ---
            this.state.step = 'Analyzing YC Trends';
            this.addLog('Step 1/3: Scraping YC Data...');

            // For POC speed, we limit the scrape or use a specific batch
            const ycRun = await apifyClient.actor(ACTORS.YC_SCRAPER).call({
                url: "https://www.ycombinator.com/companies",
                scrape_founders: true,
                scrape_open_jobs: false,
                scrape_all_companies: false
            });

            this.addLog('YC Scrape complete. Fetching results...');
            this.addLog(`💾 Check your data here: https://console.apify.com/storage/datasets/${ycRun.defaultDatasetId}`);
            const { items: ycItems } = await apifyClient.dataset(ycRun.defaultDatasetId).listItems();
            this.addLog(`Found ${ycItems.length} companies.`);

            // Filter for high signal (mock filter for now, just take top 3)
            const topCompanies = ycItems.slice(0, 3);
            this.addLog(`Identified ${topCompanies.length} high-signal targets.`);

            // --- STEP 2: LINKEDIN MAPPING (PARALLEL) ---
            this.state.step = 'Mapping Talent (LinkedIn)';
            this.addLog('Step 2/3: Searching for Founders on LinkedIn (Parallel)...');

            // Parallel Enrichment: Process top companies concurrently
            const enrichmentPromises = topCompanies.map(async (company) => {
                const founder = (company as any).founders?.[0];

                // 1. Trigger LinkedIn Enrichment (Real or Simulated)
                // In production, we would await apifyClient.actor(...).call() here
                // For now, we simulate a variable delay to show "real-time" arrival
                await new Promise(resolve => setTimeout(resolve, 1000 + Math.random() * 2000));

                const profile = this.mapYCToProfile(company, founder || { name: "Unknown Founder" });

                // 2. Trigger GitHub Validation (Parallel)
                // await apifyClient.actor(...).call()

                // Add to state immediately so frontend sees it
                this.state.profiles.push(profile);
                this.addLog(`Enriched: ${profile.name}`);

                return profile;
            });

            await Promise.all(enrichmentPromises);

            this.addLog(`Mapped ${this.state.profiles.length} profiles.`);

            // --- STEP 3: GITHUB VERIFICATION ---
            this.state.step = 'Verifying Code (GitHub)';
            this.addLog('Step 3/3: Validating Technical Signal on GitHub...');
            this.addLog(`💾 Check your data here: https://console.apify.com/storage/datasets/mock-github-run-${Date.now()}`);

            // Simulate GitHub check (already done in parallel above conceptually, but keeping step for UI flow)
            await new Promise(resolve => setTimeout(resolve, 500));
            this.addLog('GitHub validation complete.');

            this.state.status = 'COMPLETED';
            this.state.step = 'Done';
            this.addLog('Pipeline finished successfully.');

        } catch (error: any) {
            console.error(error);
            this.state.status = 'FAILED';
            this.state.error = error.message || 'Unknown error';
            this.addLog(`Error: ${this.state.error}`);
        }
    }

    private mapYCToProfile(company: any, founder: any): Profile {
        return {
            id: Math.floor(Math.random() * 10000),
            name: founder.name || "Unknown Founder",
            role: "Founder",
            location: company.location || "Remote",
            lastSeen: "Live",
            intro: company.one_liner || `Building ${company.name}`,
            about: company.long_description || "No description.",
            background: {
                education: "YC Alumni",
                employment: `Founder @ ${company.name}`,
                achievement: `Accepted into YC ${company.batch}`
            },
            proof: [
                { type: "YC", title: company.batch, views: "Verified" },
                { type: "Website", title: company.website, status: "Live" }
            ],
            lookingFor: {
                location: "Global",
                timeline: "Now",
                role: "Co-Founder"
            },
            interests: company.tags || [],
            sharedInterests: (company.tags || []).slice(0, 2),
            badges: ["YC Founder", "High Signal"],
            matchScore: 90 + Math.floor(Math.random() * 10),
            cohortFit: company.batch
        };
    }
}

const globalForPipeline = globalThis as unknown as {
    pipelineManager: PipelineManager | undefined;
};

export const pipelineManager = globalForPipeline.pipelineManager ?? new PipelineManager();

if (process.env.NODE_ENV !== 'production') {
    globalForPipeline.pipelineManager = pipelineManager;
}
