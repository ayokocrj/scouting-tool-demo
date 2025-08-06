"use client";

import Image from "next/image";
import { dark } from "@clerk/themes";
import { PricingTable } from "@clerk/nextjs";

import { useCurrentTheme } from "@/hooks/use-current-theme";

const Page = () => {
  const currentTheme = useCurrentTheme();

  return (
    <div className="relative min-h-screen w-full flex flex-col items-center justify-center overflow-hidden">
      {/* Dia-style premium background */}
      <div className="absolute inset-0 -z-10 bg-gradient-to-br from-white via-[#f5f6fa] to-[#e7eaf3]" />
      <div className="flex flex-col max-w-3xl mx-auto w-full bg-white/90 rounded-2xl shadow-xl p-6 mt-12 mb-12">
        <section className="space-y-6 pt-[16vh] 2xl:pt-48">
          <div className="flex flex-col items-center">
            <Image 
              src="/logo.svg"
              alt="Bento"
              width={50}
              height={50}
              className="hidden md:block"
            />
          </div>
          <h1 className="text-xl md:text-3xl font-bold text-center text-black">Pricing</h1>
          <p className="text-center text-black text-sm md:text-base opacity-80">
            Choose the plan that fits your needs
          </p>
          <PricingTable
            appearance={{
              baseTheme: currentTheme === "dark" ? dark : undefined,
              elements: {
                pricingTableCard: "border! shadow-none! rounded-lg!"
              }
            }}
          />
        </section>
      </div>
    </div>
  );
}
 
export default Page;