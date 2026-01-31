import pandas as pd
import logging
from typing import List, Dict, Optional, Any

logger = logging.getLogger("chatbot")

class DataLoader:
    def __init__(self, csv_path: str):
        self.csv_path = csv_path
        self.df = None
        self.load_data()

    def load_data(self):
        """Loads and cleans the dataset."""
        try:
            self.df = pd.read_csv(self.csv_path, encoding='utf-8', encoding_errors='replace')
            # Basic cleaning
            self.df.fillna("Unknown", inplace=True)
            # Normalize column names if needed (strip spaces)
            self.df.columns = [c.strip() for c in self.df.columns]
            logger.info(f"Loaded {len(self.df)} records from {self.csv_path}")
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            raise e

    def get_company_details(self, company_name: str) -> Optional[Dict[str, Any]]:
        """Exact case-insensitive lookup for a company."""
        if self.df is None:
            return None
        
        # Case insensitive match
        match = self.df[self.df['Company'].str.lower() == company_name.lower()]
        if match.empty:
            return None
        
        return match.iloc[0].to_dict()

    def filter_companies(self, sector: Optional[str] = None, location: Optional[str] = None) -> List[str]:
        """Filters companies by sector and/or location."""
        if self.df is None:
            return []
        
        filtered = self.df
        if sector:
            # Contains string match for sector
            filtered = filtered[filtered['primary_sector'].str.contains(sector, case=False, na=False)]
        if location:
            filtered = filtered[filtered['location'].str.contains(location, case=False, na=False)]
            
        return filtered['Company'].tolist()

    def get_all_companies(self) -> List[str]:
        """Returns list of all company names."""
        if self.df is None:
            return []
        return self.df['Company'].tolist()

    def get_context_text(self) -> str:
        """Creates a text blob of all data for simple context injection (if token limit allows)."""
        text_parts = []
        for _, row in self.df.iterrows():
            part = (
                f"Company: {row['Company']}\n"
                f"Sector: {row['primary_sector']}\n"
                f"Location: {row['location']}\n"
                f"Description: {row['company_background']}\n"
                f"Valuation: {row['valuation']}\n"
                f"Investors: {row['top_investors_1']}, {row['top_investors_2']}\n"
            )
            text_parts.append(part)
        return "\n---\n".join(text_parts)
