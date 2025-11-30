import { NextResponse } from 'next/server';
import { pipelineManager } from '@/lib/pipeline';

export async function POST(request: Request) {
    console.log("API Token available:", !!process.env.APIFY_API_TOKEN);
    try {
        const { sector } = await request.json();

        // Start the pipeline in the background (no await)
        pipelineManager.start(sector || 'General');

        return NextResponse.json({
            success: true,
            message: 'Pipeline started'
        });

    } catch (error: any) {
        console.error('Scan error:', error);
        return NextResponse.json({ success: false, error: error.message || 'Failed to start scan' }, { status: 500 });
    }
}
