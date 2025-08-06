"use client";

import Link from "next/link";

import { SignedIn, SignedOut, SignInButton, SignUpButton } from "@clerk/nextjs";

import { cn } from "@/lib/utils";
import { useScroll } from "@/hooks/use-scroll";
import { Button } from "@/components/ui/button";
import { UserControl } from "@/components/user-control";

export const Navbar = () => {
  const isScrolled = useScroll();

  return (
    <nav
      className={cn(
        "p-4 bg-transparent fixed top-0 left-0 right-0 z-50 transition-all duration-200 border-b border-transparent",
        isScrolled && "bg-background border-border"
      )}
    >
      <div className="max-w-5xl mx-auto w-full flex justify-between items-center">
        <Link href="/" className="bento-logo flex items-center gap-2" style={{ textDecoration: 'none' }}>
          <span className="bento-dot" />
          <span className="bento-title">Bento</span>
        </Link>
        <style jsx>{`
          .bento-dot {
            display: inline-block;
            width: 24px;
            height: 24px;
            background: #1a1a1a;
            border-radius: 50%;
            margin-right: 8px;
          }
          .bento-title {
            font-size: 20px;
            font-weight: 500;
            color: #1a1a1a;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
            letter-spacing: -0.01em;
          }
          @media (max-width: 600px) {
            .bento-title {
              font-size: 17px;
            }
            .bento-dot {
              width: 20px;
              height: 20px;
            }
          }
        `}</style>
        <SignedOut>
          <div className="flex gap-2">
            <SignUpButton>
  <Button
    size="sm"
    className="bg-white text-black border border-black rounded-full px-6 py-2 shadow-md hover:bg-neutral-100 transition-colors duration-150"
    style={{ fontWeight: 500, fontFamily: 'system-ui, sans-serif', fontSize: '1rem', letterSpacing: '-0.01em' }}
  >
    Sign up
  </Button>
</SignUpButton>
            <SignInButton>
  <Button
    size="sm"
    className="bg-black text-white rounded-full px-6 py-2 shadow-md hover:bg-neutral-900 transition-colors duration-150"
    style={{ fontWeight: 500, fontFamily: 'system-ui, sans-serif', fontSize: '1rem', letterSpacing: '-0.01em' }}
  >
    Sign in
  </Button>
</SignInButton>
          </div>
        </SignedOut>
        <SignedIn>
          <UserControl showName />
        </SignedIn>
      </div>
    </nav>
  );
};
