# CS PhD Scholarship Scraper (Render)

This service scrapes **FindAPhD** for Computer Science PhD funded scholarships and emails you daily.

## 🚀 Deploy to Render

1. Fork this repo to your GitHub.
2. Go to [Render](https://dashboard.render.com).
3. Create a **Cron Job** and link this repo.
4. Render will detect `render.yaml` and set it up.

## 🔑 Environment Variables

Set these in Render → Environment:
- `EMAIL_USER` → your Gmail address
- `EMAIL_PASS` → Gmail App Password (not your normal password)
- `EMAIL_TO` → your receiving email (default: `georgeghartey2@gmail.com`)

## 📅 Schedule
Currently runs daily at **07:00 UTC**.  
Change in `render.yaml` if you want a different schedule.
