import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mesa import Agent, Model
from mesa.time import RandomActivation
from mesa.datacollection import DataCollector
import random

### Function to Read Personality Specifications ###
def read_personality_specifications(file_path):
    df = pd.read_csv(file_path)
    gamifier_data, reward_data = {}, {}

    for _, row in df.iterrows():
        if pd.notna(row["Gamifier Codes"]):
            gamifier_data[row["Gamifier Codes"]] = {
                "type": row["type"].split(", "),
                "personality_interaction": row["personality interaction"].split(", ")
            }
        if pd.notna(row["Reward Codes"]):
            reward_data[row["Reward Codes"]] = {
                "type": row["type.1"].split(", "),
                "personality_interaction": row["personality interaction.1"].split(", ")
            }
    return gamifier_data, reward_data


### User Agent Class ###
class UserAgent(Agent):
    def __init__(self, unique_id, model, traits):
        super().__init__(unique_id, model)
        self.loyalty = traits.get('initial_loyalty', 0)
        self.motivation = traits.get('motivation', 0.5)
        self.adaptability = traits.get('adaptability', 0.5)
        self.saturation = 0  

        # Personality Traits (Big Five)
        self.extraversion = traits.get('extraversion', 0.5)
        self.neuroticism = traits.get('neuroticism', 0.5)
        self.openness = traits.get('openness', 0.5)
        self.conscientiousness = traits.get('conscientiousness', 0.5)
        self.agreeableness = traits.get('agreeableness', 0.5)

    def respond_to_intervention(self, intervention_score, gamifier, reward):
        """ Update agent's loyalty based on intervention score and personality trait effects. """
        interaction_effect = self.model.get_personality_interaction(gamifier, reward, self)

        # Compute personality alignment factor
        personality_alignment = sum(interaction_effect.values()) / len(interaction_effect.values())

        # Adjust intervention score dynamically based on alignment
        intervention_score *= (1 + personality_alignment) if personality_alignment > 0 else (1 / (1 - personality_alignment + 0.5))

        # Adjust loyalty factor based on personality influence
        PERSONALITY_WEIGHT = 1
        loyalty_factor = (
            (self.motivation * (1 - self.saturation)) *
            PERSONALITY_WEIGHT * (
                (self.extraversion * interaction_effect['Extraversion']) -
                (self.neuroticism * interaction_effect['Neuroticism']) +
                (self.agreeableness * interaction_effect['Agreeableness']) +
                (self.conscientiousness * interaction_effect['Conscientiousness']) +
                (self.openness * interaction_effect['Openness'])
            )
        )

        # Final loyalty update
        self.loyalty += intervention_score * loyalty_factor
        self.saturation = min(1, self.saturation + 0.1)


### Model Class ###
class GamificationModel(Model):
    def __init__(self, num_agents, gamifier_reward_pairs, max_rounds, gamifier_data, reward_data, score_data, community_traits, seed=42):
        random.seed(seed)
        np.random.seed(seed)
        self.num_agents = num_agents
        self.schedule = RandomActivation(self)
        self.gamifier_reward_pairs = gamifier_reward_pairs
        self.max_rounds = max_rounds
        self.round = 0
        self.running = True
        self.gamifier_data = gamifier_data
        self.reward_data = reward_data
        self.score_data = score_data

        # Create agents using the specific community's personality traits
        for i in range(self.num_agents):
            agent = UserAgent(i, self, community_traits)
            self.schedule.add(agent)

        self.datacollector = DataCollector(
            agent_reporters={"Loyalty": lambda a: a.loyalty}
        )

    def get_personality_interaction(self, gamifier, reward, agent):
        """ Get how a gamifier-reward pair interacts with an agent's personality. """
        interaction = {trait: 0 for trait in ["Extraversion", "Neuroticism", "Openness", "Conscientiousness", "Agreeableness"]}

        if gamifier in self.gamifier_data:
            for trait in self.gamifier_data[gamifier]["personality_interaction"]:
                if trait in interaction:
                    interaction[trait] += 1

        if reward in self.reward_data:
            for trait in self.reward_data[reward]["personality_interaction"]:
                if trait in interaction:
                    interaction[trait] += 1

        return interaction

    def step(self):
        if self.round >= self.max_rounds:
            self.running = False
            return

        G, R, score = self.random.choice(self.gamifier_reward_pairs)

        for agent in self.schedule.agents:
            agent.respond_to_intervention(score, G, R)

        self.datacollector.collect(self)
        self.round += 1
        self.schedule.step()


### Function to Run Simulation ###
def run_simulation(community, num_agents=100, max_rounds=10, selected_RGs=None, score_path=None, personality_path=None):
    score_data = pd.read_csv(score_path).set_index('Unnamed: 0')
    gamifier_data, reward_data = read_personality_specifications(personality_path)

    gamifier_reward_pairs = [
        (entry["gamifier"], entry["reward"], score_data.loc[entry["gamifier"], entry["reward"]])
        for entry in selected_RGs
    ]

    model = GamificationModel(num_agents, gamifier_reward_pairs, max_rounds, gamifier_data, reward_data, score_data, community["traits"])

    while model.running:
        model.step()

    all_data = model.datacollector.get_agent_vars_dataframe()
    return all_data


### Function to Visualize Results for All Communities ###
def plot_loyalty_across_communities(results):
    plt.figure(figsize=(12, 6))

    for community, data in results.items():
        avg_loyalty_per_round = data.groupby("Step")["Loyalty"].mean()
        plt.plot(avg_loyalty_per_round, marker='o', linestyle='-', label=community)

    plt.title("Loyalty Progression Across Communities", fontsize=14)
    plt.xlabel("Rounds", fontsize=12)
    plt.ylabel("Loyalty Score", fontsize=12)
    
    plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0, fontsize=10, title="Communities")
    
    plt.grid(True)
    plt.tight_layout() 
    plt.show()


def get_RGs():
    return [{"reward": "R3", "gamifier": "G10"}, {"reward": "R8", "gamifier": "G9"}, {"reward": "R4", "gamifier": "G4"}]

if __name__ == "__main__":
    selected_RGs = get_RGs()
    score_path = "rgLoyaltyCoeffs.csv"
    personality_path = "rgPersonalitySpecifications.csv"

    from example_communities import communities 

    results = {}
    for community in communities:
        print(f"Running simulation for {community['label']}...")
        results[community["label"]] = run_simulation(community, 100, 15, selected_RGs, score_path, personality_path)

    plot_loyalty_across_communities(results)
