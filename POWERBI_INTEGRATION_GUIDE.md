# Power BI Integration Guide

## Step 1: Publish Your Dashboard to Power BI Service

1. In Power BI Desktop (your current file: Data_wallet.BI)
2. Click **File → Publish → Publish to Power BI**
3. Sign in with your Microsoft account
4. Select a workspace (or use "My workspace")
5. Click **Select**
6. Wait for "Success! Your file has been published to Power BI"

## Step 2: Get the Embed URL

### Option A: Publish to Web (Public - Anyone can view)
1. Go to https://app.powerbi.com
2. Find your report "Data_wallet BI"
3. Click on the report to open it
4. Click **File → Embed report → Publish to web (public)**
5. Click **Create embed code**
6. **Copy the iframe src URL** (it looks like: https://app.powerbi.com/view?r=...)
7. Click **Close**

### Option B: Secure Embed (Private - Only authenticated users)
1. Go to https://app.powerbi.com
2. Find your report "Data_wallet BI"
3. Click on the report
4. Click **File → Embed report → Website or portal**
5. **Copy the Embed URL** (it looks like: https://app.powerbi.com/reportEmbed?...)

## Step 3: Add URL to Your Django Website

Edit the file: `tracker/views.py`

Find the `powerbi_dashboard` function (around line 169) and replace:

```python
'powerbi_embed_url': ''  # Add your Power BI embed URL here
```

With:

```python
'powerbi_embed_url': 'YOUR_COPIED_URL_HERE'
```

Example:
```python
'powerbi_embed_url': 'https://app.powerbi.com/view?r=eyJrIjoiMTIzNDU2...'
```

## Step 4: Test Your Integration

1. Make sure your Django server is running
2. Go to: http://127.0.0.1:8000/powerbi/
3. You should see your Power BI dashboard embedded!

## Troubleshooting

- **If the dashboard doesn't load**: Check that the URL is correct and has no extra quotes
- **If you see "Access denied"**: Use "Publish to web" option for public access
- **If the page is blank**: Make sure you copied the full URL including https://

## Alternative: Link to Power BI Online (Quick Option)

If embedding doesn't work, you can simply add a link to open Power BI in a new tab:
1. Publish your report to Power BI Service
2. Copy the report URL from your browser
3. Add it as a link in your website navigation
