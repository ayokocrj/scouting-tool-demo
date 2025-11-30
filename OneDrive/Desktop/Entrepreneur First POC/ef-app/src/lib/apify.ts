import { ApifyClient } from 'apify-client';

// Initialize the client with the API token from environment variables
// We will ask the user to provide this in .env.local
export const apifyClient = new ApifyClient({
    token: process.env.APIFY_API_TOKEN,
});

// Actor IDs
export const ACTORS = {
    YC_SCRAPER: 'wHFYMA8uTMrmdhjfK',
    LINKEDIN_COMPANY: 'apimaestro/linkedin-company-employees-scraper-no-cookies',
    LINKEDIN_PROFILE: 'VhxlqQXRwhW8H5hNV', // User provided ID
    GITHUB_PROFILE: 'saswave/github-profile-scraper',
};

// Types for Actor Inputs
export interface YCScraperInput {
    scrape_founders: boolean;
    scrape_open_jobs: boolean;
    url: string;
    scrape_all_companies: boolean;
}

export interface LinkedInCompanyInput {
    companyUrl: string;
    limit: number;
}

export interface LinkedInProfileInput {
    profileUrl: string;
}

export interface GitHubProfileInput {
    username: string;
}
