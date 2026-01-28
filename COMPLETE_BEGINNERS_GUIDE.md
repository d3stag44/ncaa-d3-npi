# 🎯 Getting Your NCAA D3 NPI Website LIVE
## The Complete Beginner's Guide (No Experience Required!)

Think of this like building a LEGO house. We'll go step by step, and I'll explain everything simply.

---

## 📋 Table of Contents
1. [What You Need Before Starting](#step-0-what-you-need)
2. [Set Up Your Computer](#step-1-set-up-your-computer)
3. [Get Your Files Ready](#step-2-get-your-files-ready)
4. [Choose Where to Put Your Website](#step-3-choose-where-to-put-your-website)
5. [Put Your Website Online](#step-4-put-your-website-online)
6. [Make It Update Every Day](#step-5-make-it-update-every-day)
7. [Get Your Own Domain Name](#step-6-get-your-own-domain-name)
8. [What to Do If Something Breaks](#troubleshooting)

---

## Step 0: What You Need Before Starting

### Things You Already Have ✅
- ✅ All the code files (you downloaded them from me!)
- ✅ A computer with internet

### Things You'll Need to Get (Free Options Available!)
- 🆓 **A place to host your website** (like renting a spot on the internet)
- 🆓 **A domain name** (like "mynpiwebsite.com") - OPTIONAL for now
- ⏰ **About 2-3 hours** to set everything up

### Money Needed
- **$0 to start** (using free options)
- **$5-20/month** if you want it to be more professional later

---

## Step 1: Set Up Your Computer

Think of this like installing the tools you need to build with LEGOs.

### For Mac Users 🍎

#### 1A. Open Terminal
```
1. Press Command + Space
2. Type "terminal"
3. Press Enter
```
A black window will appear. This is your "command center"!

#### 1B. Install Homebrew (The Tool Installer)
```bash
# Copy this whole line and paste it into Terminal, then press Enter:
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```
💡 **What this does:** Installs a "tool installer" so we can install other things easily.

Wait 5-10 minutes. It will ask for your password - type it (you won't see it, but it's working!).

#### 1C. Install Python
```bash
brew install python3
```
💡 **What this does:** Python is the language our code speaks. This installs it.

#### 1D. Install Chrome Driver
```bash
brew install chromedriver
```
💡 **What this does:** This lets your code control a web browser to get NCAA data.

---

### For Windows Users 🪟

#### 1A. Install Python
1. Go to: https://www.python.org/downloads/
2. Click the big yellow "Download Python" button
3. Run the installer
4. **IMPORTANT:** Check the box that says "Add Python to PATH"
5. Click "Install Now"

#### 1B. Open Command Prompt
```
1. Press Windows Key
2. Type "cmd"
3. Press Enter
```

#### 1C. Install Chrome Driver
1. Go to: https://chromedriver.chromium.org/downloads
2. Download the version that matches your Chrome version
   - To check Chrome version: Open Chrome → Three dots → Help → About Chrome
3. Unzip the file
4. Move `chromedriver.exe` to `C:\Windows\`

---

## Step 2: Get Your Files Ready

Think of this like organizing your LEGO pieces before building.

### 2A. Create Your Project Folder

**Mac:**
```bash
# In Terminal:
cd ~/Desktop
mkdir ncaa-npi-website
cd ncaa-npi-website
```

**Windows:**
```cmd
# In Command Prompt:
cd Desktop
mkdir ncaa-npi-website
cd ncaa-npi-website
```

💡 **What this does:** Creates a folder on your Desktop called "ncaa-npi-website"

### 2B. Put All Your Downloaded Files Here

Move these files into the `ncaa-npi-website` folder:
- ✅ `demo_website.html`
- ✅ `integrated_npi_system.py`
- ✅ `ncaa_stats_scraper.py`
- ✅ `npi_calculator.py`
- ✅ `requirements.txt`
- ✅ `requirements_scraper.txt`
- ✅ All other files you downloaded

### 2C. Install Required Software

```bash
# Copy and paste this:
pip3 install -r requirements.txt
pip3 install -r requirements_scraper.txt
```

💡 **What this does:** Installs all the helper tools our code needs.

---

## Step 3: Choose Where to Put Your Website

You have 3 options. I'll explain each like you're 10:

### Option A: Netlify (EASIEST - Start Here!) 🌟
**Cost:** FREE  
**Best for:** Getting started quickly  
**Like:** Putting your LEGO house on display at school

### Option B: Vercel
**Cost:** FREE  
**Best for:** Also very easy, similar to Netlify  
**Like:** Another school display case

### Option C: Your Own Server (DigitalOcean)
**Cost:** $6/month  
**Best for:** When you want full control  
**Like:** Having your own store to display your LEGO house

**👉 Let's start with Option A (Netlify) - it's the easiest!**

---

## Step 4: Put Your Website Online (Using Netlify)

### 4A. Create a Netlify Account

1. Go to: https://www.netlify.com
2. Click "Sign Up"
3. Use your email or GitHub account (create one if needed)
4. It's FREE - don't worry!

### 4B. Prepare Your Website Folder

We need to make a special folder just for the website:

```bash
# In your Terminal/Command Prompt (in the ncaa-npi-website folder):
mkdir website-deploy
cp demo_website.html website-deploy/index.html
cp npi_rankings.json website-deploy/
```

💡 **What this does:** 
- Creates a new folder called "website-deploy"
- Copies your website HTML as "index.html" (the main page)
- Copies the data file

### 4C. Upload to Netlify

**Method 1: Drag & Drop (Super Easy!)**

1. Log in to Netlify
2. Look for the big box that says "Want to deploy a new site without connecting to Git?"
3. **Drag your entire `website-deploy` folder** into that box
4. Wait 30 seconds
5. 🎉 **DONE!** Netlify gives you a URL like: `random-name-123.netlify.app`

**That's your live website!** You can visit it right now!

### 4D. Get a Better URL (Optional)

Your website has a random name like `magical-unicorn-123.netlify.app`. Let's make it better:

1. In Netlify, click on your site
2. Click "Site settings"
3. Click "Change site name"
4. Type something like: `ncaa-d3-npi-rankings`
5. Now your URL is: `ncaa-d3-npi-rankings.netlify.app`

**🎊 CONGRATULATIONS! Your website is LIVE on the internet!**

Share this URL with anyone, anywhere in the world!

---

## Step 5: Make It Update Every Day

Right now, your website shows the same data forever. Let's make it update every morning!

### Understanding the Problem

Think of it like this:
- Your website is like a poster on a wall
- The data (rankings) is like the information written on the poster
- Right now, the poster never changes
- We want to rewrite the poster every morning with new information

### The Solution: Three Parts

#### Part A: GitHub (Free Storage)
#### Part B: GitHub Actions (Free Robot that Runs Your Code)
#### Part C: Netlify Updates Automatically

Let's do it:

### 5A. Create a GitHub Account

1. Go to: https://github.com
2. Click "Sign up"
3. Choose a username (like: `johnsbasketballdata`)
4. Use your email
5. Click through the setup (all free options)

### 5B. Install GitHub Desktop (Makes Everything Easy)

**Mac/Windows:**
1. Go to: https://desktop.github.com
2. Download and install
3. Open it and sign in with your GitHub account

### 5C. Create Your Repository (Project Storage)

1. In GitHub Desktop, click "Create New Repository"
2. Name: `ncaa-d3-npi`
3. Local Path: Choose your Desktop
4. Check "Initialize with README"
5. Click "Create Repository"

### 5D. Add Your Files

1. Find the new `ncaa-d3-npi` folder on your Desktop
2. Copy ALL your downloaded files into it:
   - `integrated_npi_system.py`
   - `ncaa_stats_scraper.py`
   - `demo_website.html`
   - `requirements.txt`
   - Everything else!

3. In GitHub Desktop, you'll see all files listed
4. Bottom left, type: "Initial commit - my awesome NPI website"
5. Click "Commit to main"
6. Click "Publish repository"
7. Make sure "Keep this code private" is UNCHECKED (so it's public)
8. Click "Publish Repository"

### 5E. Create the Auto-Update Script

This is like programming a robot to do your homework every morning!

1. In your `ncaa-d3-npi` folder, create these folders:
   ```
   ncaa-d3-npi/
   └── .github/
       └── workflows/
   ```

2. Inside `workflows`, create a file called `update-rankings.yml`

3. Open it in Notepad (Windows) or TextEdit (Mac) and paste this:

```yaml
name: Update Rankings Daily

on:
  schedule:
    # Runs at 7 AM PST (3 PM UTC) every day
    - cron: '0 15 * * *'
  workflow_dispatch:  # Allows manual trigger

jobs:
  update-rankings:
    runs-on: ubuntu-latest
    
    steps:
    - name: Checkout code
      uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install -r requirements_scraper.txt
    
    - name: Run NPI calculation
      run: python integrated_npi_system.py
    
    - name: Commit and push if changed
      run: |
        git config --global user.email "action@github.com"
        git config --global user.name "GitHub Action"
        git add npi_rankings.json
        git commit -m "Update rankings - $(date)" || exit 0
        git push
```

4. Save the file

5. In GitHub Desktop:
   - You'll see the new file
   - Type: "Add auto-update workflow"
   - Click "Commit to main"
   - Click "Push origin"

### 5F. Connect Netlify to GitHub

Now we connect your website to update automatically:

1. Go to Netlify (netlify.com)
2. Click "Add new site" → "Import an existing project"
3. Choose "GitHub"
4. Find your `ncaa-d3-npi` repository
5. Click on it
6. Settings:
   - **Build command:** Leave blank
   - **Publish directory:** Type `./`
   - Click "Deploy site"

Now, every day at 7 AM PST:
1. GitHub runs your Python code
2. Creates new rankings
3. Netlify automatically updates your website

**🤖 You now have a robot that updates your website every day!**

---

## Step 6: Get Your Own Domain Name (Optional)

Right now: `ncaa-d3-npi-rankings.netlify.app`  
Make it: `ncaad3rankings.com` (or whatever you want!)

### 6A. Buy a Domain Name

**Cheapest Options:**
1. **Namecheap** (https://namecheap.com) - $10-15/year
2. **Google Domains** (https://domains.google) - $12/year
3. **Porkbun** (https://porkbun.com) - $8-10/year

**Steps:**
1. Go to one of those sites
2. Search for a name like: `ncaad3npi.com` or `d3hoopsrankings.com`
3. If it's available (green checkmark), add to cart
4. Check out and pay
5. You now own that domain for 1 year!

### 6B. Connect Domain to Netlify

1. In Netlify, go to your site
2. Click "Domain settings"
3. Click "Add custom domain"
4. Type your domain: `yourdomain.com`
5. Click "Verify"
6. It will give you DNS settings

7. Go back to where you bought your domain (Namecheap, etc.)
8. Find "DNS Settings" or "Manage DNS"
9. Add these records:
   - **Type:** A Record
   - **Host:** @
   - **Value:** (Netlify will tell you - usually something like `75.2.60.5`)
   
10. Wait 30 minutes to 24 hours for it to work

**🌐 Now people can visit yourdomain.com and see your website!**

---

## 🎉 You're Done! What You Have Now:

✅ A beautiful website showing NCAA D3 NPI rankings  
✅ Data that updates automatically every morning at 7 AM  
✅ A website that's accessible from anywhere in the world  
✅ (Optional) Your own custom domain name  

---

## 📊 Summary of Costs

### FREE Option (What I Recommend to Start):
- ✅ Netlify hosting: **FREE**
- ✅ GitHub: **FREE**
- ✅ Domain: Use Netlify's free subdomain
- ✅ **Total: $0/month**

### Professional Option:
- Website hosting (Netlify): **FREE**
- Domain name: **$10-15/year** ($1/month)
- **Total: ~$1/month**

---

## Troubleshooting (When Things Don't Work)

### "Command not found"
**Problem:** Computer doesn't know what you're typing  
**Solution:** Did you install Python? Try `python3` instead of `python`

### "Permission denied"
**Problem:** Computer won't let you do something  
**Solution:** Add `sudo` before your command (Mac/Linux) or run as Administrator (Windows)

### Website shows old data
**Problem:** Auto-update isn't working  
**Solution:**
1. Go to GitHub
2. Click on your repository
3. Click "Actions" tab
4. Check if the workflow ran
5. Look for errors in red

### Can't upload to Netlify
**Problem:** Files too large or wrong format  
**Solution:** Make sure you're only uploading:
- `index.html` (renamed from `demo_website.html`)
- `npi_rankings.json`
Nothing else needs to go on Netlify!

### Python errors
**Problem:** Code won't run  
**Solution:**
1. Make sure all files are in the same folder
2. Run: `pip3 install -r requirements.txt` again
3. Check that you're in the right folder: `pwd` (Mac) or `cd` (Windows)

---

## 🆘 Need More Help?

### Quick Checks:
1. ✅ Are you in the right folder? (`cd ncaa-npi-website`)
2. ✅ Did you install Python? (Type: `python3 --version`)
3. ✅ Are all files in the same place?
4. ✅ Did you copy the commands exactly as shown?

### Testing Each Part:

**Test 1: Does Python Work?**
```bash
python3 --version
```
Should show: `Python 3.9.x` or higher

**Test 2: Can You Generate Rankings?**
```bash
cd ~/Desktop/ncaa-npi-website
python3 integrated_npi_system.py
```
Should show the Top 10 teams and create `npi_rankings.json`

**Test 3: Does the Website Work Locally?**
```bash
# Just double-click demo_website.html
```
Should open in your browser and show rankings

**Test 4: Is GitHub Actions Working?**
1. Go to GitHub.com
2. Your repository → Actions tab
3. See green checkmarks? ✅ It's working!
4. See red X's? ❌ Click to see what went wrong

---

## 📱 What It Looks Like When Done

Your friends can visit your website and see:
- 🏀 NCAA Division 3 basketball rankings
- 📊 Updated every morning automatically
- 🔍 Search for their favorite team
- 📈 See trends and changes
- 💻 Works on phone, tablet, or computer

---

## 🚀 Next Level (After You're Comfortable)

Once everything is working, you can:

1. **Add More Features:**
   - Historical rankings (track changes over time)
   - Conference standings pages
   - Team comparison tools
   - Email alerts when your favorite team's rank changes

2. **Make It Faster:**
   - Add caching
   - Optimize images
   - Use a CDN

3. **Make Money (Optional):**
   - Add Google AdSense (ads)
   - Patreon for supporters
   - Premium features

But don't worry about these now. First, just get it working!

---

## ✅ Final Checklist

Before considering yourself "done," make sure:

- [ ] Website loads in your browser
- [ ] You can search for teams
- [ ] Rankings show up correctly
- [ ] Website is live on Netlify
- [ ] You can share the URL with friends
- [ ] GitHub Actions ran successfully at least once
- [ ] You understand where all your files are
- [ ] You've bookmarked your Netlify dashboard
- [ ] You've bookmarked your GitHub repository

---

## 🎊 Congratulations!

You've just:
- Built a website from scratch
- Set up automatic data collection
- Deployed to the internet
- Created something thousands of people can use

And you did it with **zero prior experience**!

You're now a website owner. How cool is that? 🚀

---

## Quick Reference Card (Print This!)

```
┌─────────────────────────────────────────────┐
│         QUICK REFERENCE CARD                │
├─────────────────────────────────────────────┤
│ Website URL: ________________________       │
│                                             │
│ Netlify Login: _____________________        │
│                                             │
│ GitHub Username: ___________________        │
│                                             │
│ Update Time: 7:00 AM PST Daily             │
│                                             │
│ COMMANDS I USE:                             │
│                                             │
│ Generate rankings:                          │
│ $ python3 integrated_npi_system.py         │
│                                             │
│ Open folder:                                │
│ $ cd ~/Desktop/ncaa-npi-website            │
│                                             │
│ Check Python:                               │
│ $ python3 --version                         │
│                                             │
│ FILES LOCATION:                             │
│ Desktop → ncaa-npi-website                  │
│                                             │
│ HELP:                                       │
│ 1. Read error message                       │
│ 2. Google the exact error                   │
│ 3. Check file locations                     │
└─────────────────────────────────────────────┘
```

---

**Questions? Issues? Stuck?**

Remember: Every programmer gets stuck. It's normal!  
The trick is breaking problems into tiny pieces.

You've got this! 💪
