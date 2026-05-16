---
name: "Turkish E-commerce Domain & Platform Setup"
version: "1.0"
description: "Complete workflow for Turkish e-commerce domain strategy, platform selection, and initial setup with focus on zero-traffic site transitions"
author: "JARVIS"
tags: ["e-commerce", "domain", "squarespace", "google-workspace", "turkish-market", "startup"]
category: "jarvis"
---

# Turkish E-commerce Domain & Platform Setup

Complete workflow for domain strategy, platform selection, and business email setup for Turkish e-commerce startups.

## When to Use This Skill

- Turkish e-commerce brand launching or pivoting
- Domain selection and migration decisions  
- Squarespace + Google Workspace integration
- Zero-traffic site transitions (fresh start scenarios)
- Fashion/accessories brand platform setup

## Domain Strategy Framework

### **Turkish Market Domain Options**

**1. .com.tr Domains**
- **Cost:** ₺35-50/year
- **Pros:** Local SEO boost, higher Turkish consumer trust, government preference
- **Cons:** Length restrictions, bureaucracy
- **Best for:** Established businesses, B2B, local market focus

**2. .com Domains**  
- **Cost:** ₺60-80/year
- **Pros:** International recognition, no restrictions, easy management
- **Cons:** No local SEO advantage
- **Best for:** Export-oriented businesses, international expansion plans

**3. Alternative TLDs (.studio, .store, .shop)**
- **Cost:** ₺80-120/year  
- **Pros:** Modern branding, category clarity, memorability
- **Cons:** Lower consumer familiarity, potential typing errors
- **Best for:** Creative brands, boutique positioning, modern image

### **Zero-Traffic Site Transition Strategy**

**When Current Site Has No Traffic/Sales:**
1. **Verify zero traffic** (check analytics, test site accessibility)
2. **Start fresh approach** - don't waste time on complex migrations
3. **Use "Coming Soon" period** for preparation and content creation
4. **Focus resources on new domain strength** vs. preserving nothing

**Traffic Verification Checklist:**
- Test site accessibility: `curl -I https://domain.com`
- Check DNS propagation: `dig domain.com`
- Verify response codes and load times
- Analyze actual content (often just placeholder pages)

## Squarespace Setup Workflow

### **Phase 1: Domain Purchase & Verification**
1. **Purchase domain** through Squarespace Domains
2. **Verify DNS propagation** (may take 4-24 hours)
3. **Test accessibility** before proceeding with site creation

### **Phase 2: Site Creation**
1. Navigate to domain management panel
2. Click **"BİR WEB SİTESİ OLUŞTURUN"** (Create a Website)
3. Select **"Online Store"** for e-commerce
4. Choose template:
   - **Avenue**: Fashion brands, clean layout
   - **Bedford**: Boutique stores, product-focused
   - **Pacific**: Modern e-commerce, mobile-first
   - **Brine**: Minimalist design, premium feel

### **Phase 3: Domain Connection**
- Site automatically connects to purchased domain
- SSL certificate provisions automatically
- "Coming Soon" page replaced with actual site

## Google Workspace Integration

### **Setup Process**
1. In Squarespace: **Settings** → **Email**
2. Select **"Connect Google Workspace"**
3. Choose **"Mevcut alanınızı kullanarak ayarlayın"** (Use existing domain)
4. Enter domain name exactly as purchased
5. Business details:
   - **Business Name:** Use simple brand name (e.g., "ANEVE")
   - **Country:** Turkey
   - **Industry:** Fashion & Apparel / Retail
   - **Employees:** 1-9 (for startups)

### **Recommended Email Structure**
- `info@domain.com` - General inquiries
- `siparis@domain.com` - Orders and sales
- `destek@domain.com` - Customer support  
- `[founder]@domain.com` - Personal founder email

### **Google Workspace Plans**
- **Business Starter:** ₺180/month (30GB storage, basic features)
- **Business Standard:** ₺360/month (2TB storage, enhanced features)
- Start with Starter, upgrade as needed

## Common Pitfalls & Solutions

### **"Page Not Found" After Domain Purchase**
**Cause:** Domain purchased but no site created yet
**Solution:** 
1. Create website through Squarespace dashboard
2. Clear browser DNS cache: `sudo dscacheutil -flushcache` (Mac)
3. Try HTTPS explicitly: `https://domain.com`
4. Wait for full DNS propagation (up to 24 hours)

### **Google Workspace Setup Blocks**
**Cause:** Trying to set up email before site is published
**Solution:**
1. Publish basic site first (even with placeholder content)
2. Verify domain ownership through Squarespace
3. Then proceed with Google Workspace connection

### **Domain Verification Failures**
**Cause:** DNS records not properly configured
**Solution:**
- Let Squarespace handle DNS automatically
- Don't manually edit DNS records during initial setup
- Contact Squarespace support for verification issues

## Success Metrics

**Week 1 Goals:**
- ✅ Domain resolving properly
- ✅ Basic site published and accessible
- ✅ Business email addresses working
- ✅ SSL certificate active
- ✅ Mobile responsiveness verified

**Week 2 Goals:**  
- ✅ 3-5 products listed with photos
- ✅ Payment processing configured
- ✅ Shipping zones set up for Turkey
- ✅ Social media accounts linked
- ✅ First test order completed

## Templates & Scripts

### Email Signature Template
```
[Founder Name]
Founder & Creative Director
[BRAND NAME]

📧 [email]@[domain].com
🌐 [domain].com  
📱 +90 XXX XXX XX XX
```

### DNS Verification Script
```bash
#!/bin/bash
# Quick domain health check
DOMAIN="$1"
echo "=== DNS Status for $DOMAIN ==="
dig +short A $DOMAIN
echo "=== HTTP Response ==="
curl -I https://$DOMAIN
echo "=== SSL Check ==="
curl -vI https://$DOMAIN 2>&1 | grep -E "(SSL|TLS|certificate)"
```

## Related Skills
- `jarvis-yaratici` - Brand messaging and content creation
- `jarvis-arastirma` - Market research and competitive analysis
- `google-workspace` - Advanced G Suite configuration