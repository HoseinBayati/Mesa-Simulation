import numpy as np

communities = [
    {
        "label": "Sales Teams (Amazon, Coca-Cola, Salesforce)",
        # ✔ Highly competitive & extraverted, thrives on public recognition
        # ✔ Prefers goal-based rewards, leaderboards, and social gamification
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.8, 1),  
            'adaptability': np.random.uniform(0.5, 0.9),  
            'extraversion': np.random.uniform(0.8, 1),  
            'neuroticism': np.random.uniform(0.1, 0.4),  
            'openness': np.random.uniform(0.4, 0.7),  
            'conscientiousness': np.random.uniform(0.7, 1),  
            'agreeableness': np.random.uniform(0.2, 0.5),  
        }
    },
    {
        "label": "Software Developers & Data Scientists (Google, MIT CS)",
        # ✔ Logical, introverted, high openness, prefers structured gamification
        # ✔ Avoids competition, prefers self-paced progress & mastery rewards
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.6, 1),  
            'adaptability': np.random.uniform(0.3, 0.7),  
            'extraversion': np.random.uniform(0.2, 0.5),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.7, 1),  
            'conscientiousness': np.random.uniform(0.8, 1),  
            'agreeableness': np.random.uniform(0.5, 0.8),  
        }
    },
    {
        "label": "Customer Support Agents (Delta Airlines, Healthcare CS)",
        # ✔ High neuroticism, prefers stability & low-pressure environments
        # ✔ Avoids leaderboards, prefers consistent recognition-based gamification
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.4, 0.8),  
            'adaptability': np.random.uniform(0.2, 0.6),  
            'extraversion': np.random.uniform(0.3, 0.6),  
            'neuroticism': np.random.uniform(0.7, 1),  
            'openness': np.random.uniform(0.4, 0.7),  
            'conscientiousness': np.random.uniform(0.6, 1),  
            'agreeableness': np.random.uniform(0.6, 1),  
        }
    },
    {
        "label": "Creative Marketing Teams (Pixar, Spotify)",
        # ✔ Highly open & adaptable, thrives on creative exploration
        # ✔ Prefers storytelling gamification, immersive AR/VR experiences
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.7, 1),  
            'adaptability': np.random.uniform(0.8, 1),  
            'extraversion': np.random.uniform(0.5, 0.8),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.9, 1),  
            'conscientiousness': np.random.uniform(0.5, 0.8),  
            'agreeableness': np.random.uniform(0.4, 0.8),  
        }
    },
    {
        "label": "Healthcare Workers & Non-Profits (Doctors Without Borders, Red Cross)",
        # ✔ Community-oriented, highly agreeable
        # ✔ Prefers collaborative gamification, team-based rewards
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.6, 1),  
            'adaptability': np.random.uniform(0.6, 1),  
            'extraversion': np.random.uniform(0.5, 0.8),  
            'neuroticism': np.random.uniform(0.2, 0.5),  
            'openness': np.random.uniform(0.5, 0.9),  
            'conscientiousness': np.random.uniform(0.5, 0.9),  
            'agreeableness': np.random.uniform(0.8, 1),  
        }
    },
    {
        "label": "University Researchers (Academia - Harvard, Stanford)",
        # ✔ Highly conscientious, introverted, knowledge-seeking
        # ✔ Prefers progress tracking, structured knowledge-based gamification
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.8, 1),  
            'adaptability': np.random.uniform(0.4, 0.7),  
            'extraversion': np.random.uniform(0.2, 0.5),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.8, 1),  
            'conscientiousness': np.random.uniform(0.9, 1),  
            'agreeableness': np.random.uniform(0.5, 0.8),  
        }
    },
    {
        "label": "Military & Police Training (US Army, FBI Academy)",
        # ✔ Highly conscientious & disciplined
        # ✔ Prefers clear, structured goal-based progression & performance incentives
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.8, 1),  
            'adaptability': np.random.uniform(0.3, 0.7),  
            'extraversion': np.random.uniform(0.5, 0.8),  
            'neuroticism': np.random.uniform(0.2, 0.5),  
            'openness': np.random.uniform(0.4, 0.7),  
            'conscientiousness': np.random.uniform(0.9, 1),  
            'agreeableness': np.random.uniform(0.2, 0.6),  
        }
    },
    {
        "label": "Entrepreneurs & Startups (Silicon Valley Founders)",
        # ✔ Highly motivated, open to risk, adaptable
        # ✔ Prefers self-driven rewards, experimentation-based gamification
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.9, 1),  
            'adaptability': np.random.uniform(0.9, 1),  
            'extraversion': np.random.uniform(0.5, 0.8),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.9, 1),  
            'conscientiousness': np.random.uniform(0.5, 0.8),  
            'agreeableness': np.random.uniform(0.4, 0.7),  
        }
    },
    {
        "label": "High School Students (General Student Populations)",
        # ✔ Diverse traits, medium motivation & adaptability
        # ✔ Prefers social learning gamification, collaborative progress tracking
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.5, 0.9),  
            'adaptability': np.random.uniform(0.5, 0.9),  
            'extraversion': np.random.uniform(0.4, 0.7),  
            'neuroticism': np.random.uniform(0.3, 0.7),  
            'openness': np.random.uniform(0.5, 0.9),  
            'conscientiousness': np.random.uniform(0.5, 0.8),  
            'agreeableness': np.random.uniform(0.5, 0.8),  
        }
    },
    {
        "label": "Artists & Musicians (Independent Creatives, YouTubers, Musicians)",
        # ✔ Highly open, exploratory, and independent-minded
        # ✔ Prefers creativity-driven rewards, narrative-based gamification
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.7, 1),  
            'adaptability': np.random.uniform(0.8, 1),  
            'extraversion': np.random.uniform(0.5, 0.9),  
            'neuroticism': np.random.uniform(0.2, 0.6),  
            'openness': np.random.uniform(0.9, 1),  
            'conscientiousness': np.random.uniform(0.4, 0.7),  
            'agreeableness': np.random.uniform(0.5, 0.9),  
        }
    },
    {
        "label": "Financial Analysts & Accountants (Goldman Sachs, PwC)",
        # ✔ Highly conscientious, detail-oriented, and risk-averse
        # ✔ Prefers progress tracking, structured rewards, and milestone recognition
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.8, 1),  
            'adaptability': np.random.uniform(0.3, 0.6),  
            'extraversion': np.random.uniform(0.3, 0.6),  
            'neuroticism': np.random.uniform(0.4, 0.7),  
            'openness': np.random.uniform(0.3, 0.6),  
            'conscientiousness': np.random.uniform(0.9, 1),  
            'agreeableness': np.random.uniform(0.4, 0.7),  
        }
    },
    {
        "label": "Gamers & eSports Professionals (Twitch Streamers, Pro Gamers)",
        # ✔ Highly competitive, extraverted, risk-tolerant
        # ✔ Prefers leaderboards, achievements, time-limited challenges
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.8, 1),  
            'adaptability': np.random.uniform(0.6, 1),  
            'extraversion': np.random.uniform(0.7, 1),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.6, 1),  
            'conscientiousness': np.random.uniform(0.5, 0.8),  
            'agreeableness': np.random.uniform(0.3, 0.7),  
        }
    },
    {
        "label": "Medical Students & Resident Doctors (Harvard Medical School, Johns Hopkins)",
        # ✔ Highly conscientious, analytical, and disciplined
        # ✔ Prefers structured milestone-based progression, mentorship rewards
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.8, 1),  
            'adaptability': np.random.uniform(0.5, 0.8),  
            'extraversion': np.random.uniform(0.4, 0.7),  
            'neuroticism': np.random.uniform(0.4, 0.7),  
            'openness': np.random.uniform(0.7, 1),  
            'conscientiousness': np.random.uniform(0.9, 1),  
            'agreeableness': np.random.uniform(0.6, 1),  
        }
    },
    {
        "label": "Construction Workers & Engineers (Civil Engineers, Architecture Firms)",
        # ✔ Highly structured, conscientious, but moderate adaptability
        # ✔ Prefers goal-oriented challenges, incremental reward systems
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.7, 1),  
            'adaptability': np.random.uniform(0.4, 0.7),  
            'extraversion': np.random.uniform(0.4, 0.7),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.5, 0.8),  
            'conscientiousness': np.random.uniform(0.9, 1),  
            'agreeableness': np.random.uniform(0.5, 0.8),  
        }
    },
    {
        "label": "Journalists & Investigative Reporters (New York Times, BBC)",
        # ✔ Highly curious, open to new ideas, risk-taking
        # ✔ Prefers exploratory, story-driven gamification systems
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.6, 1),  
            'adaptability': np.random.uniform(0.7, 1),  
            'extraversion': np.random.uniform(0.6, 0.9),  
            'neuroticism': np.random.uniform(0.3, 0.7),  
            'openness': np.random.uniform(0.9, 1),  
            'conscientiousness': np.random.uniform(0.5, 0.8),  
            'agreeableness': np.random.uniform(0.4, 0.8),  
        }
    },
    {
        "label": "Prison Inmates (Rehabilitation Programs)",
        # ✔ High neuroticism, low agreeableness, moderate extraversion
        # ✔ Prefers structured, mentorship-based gamification
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.4, 0.7),  
            'adaptability': np.random.uniform(0.3, 0.6),  
            'extraversion': np.random.uniform(0.4, 0.8),  
            'neuroticism': np.random.uniform(0.7, 1),  
            'openness': np.random.uniform(0.3, 0.6),  
            'conscientiousness': np.random.uniform(0.4, 0.7),  
            'agreeableness': np.random.uniform(0.2, 0.5),    
        }
    },
    {
        "label": "Government Employees (Public Sector, Civil Servants)",
        # ✔ Highly conscientious, risk-averse, structure-dependent
        # ✔ Prefers stable, long-term milestone-based rewards
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.6, 0.9),  
            'adaptability': np.random.uniform(0.3, 0.7),  
            'extraversion': np.random.uniform(0.3, 0.6),  
            'neuroticism': np.random.uniform(0.4, 0.7),  
            'openness': np.random.uniform(0.4, 0.7),  
            'conscientiousness': np.random.uniform(0.9, 1),  
            'agreeableness': np.random.uniform(0.5, 0.8),     
        }
    },
    {
        "label": "Professional Athletes (Olympic Teams, NFL, NBA)",
        # ✔ Highly competitive, structured, but adaptable under pressure
        # ✔ Prefers goal-driven leaderboards, time-sensitive challenges
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.9, 1),  
            'adaptability': np.random.uniform(0.6, 1),  
            'extraversion': np.random.uniform(0.7, 1),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.6, 0.9),  
            'conscientiousness': np.random.uniform(0.8, 1),  
            'agreeableness': np.random.uniform(0.4, 0.7),  
        }
    },
    {
        "label": "Social Media Influencers (TikTok, Instagram, YouTube)",
        # ✔ Highly extraverted, adaptable, enjoys attention & social validation
        # ✔ Prefers public recognition, status-oriented gamification (badges, leaderboards, viral challenges)
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.8, 1),  
            'adaptability': np.random.uniform(0.8, 1),  
            'extraversion': np.random.uniform(0.9, 1),  
            'neuroticism': np.random.uniform(0.3, 0.6),  
            'openness': np.random.uniform(0.6, 1),  
            'conscientiousness': np.random.uniform(0.4, 0.7),  
            'agreeableness': np.random.uniform(0.5, 0.8),  
        }
    },
    {
        "label": " Stay-at-Home Parents & Caregivers",
        # ✔ Highly agreeable, structured but adaptable, motivated by responsibility
        # ✔ Prefers progress tracking, milestone-based incentives, long-term rewards
        "traits": {
            'initial_loyalty': np.random.uniform(0, 1),
            'motivation': np.random.uniform(0.7, 1),  
            'adaptability': np.random.uniform(0.6, 1),  
            'extraversion': np.random.uniform(0.4, 0.7),  
            'neuroticism': np.random.uniform(0.3, 0.7),  
            'openness': np.random.uniform(0.5, 0.9),  
            'conscientiousness': np.random.uniform(0.7, 1),  
            'agreeableness': np.random.uniform(0.8, 1),  
        }
    },
]
