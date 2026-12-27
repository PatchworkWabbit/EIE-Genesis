# PRIME-ANIME Battle Engine v0.1.0 | Wabbit Quest experimental branch
# Original 2026-09-17 source retained; legacy arena and new game-side adaptive mode.
import random
import argparse
import contextlib
import hashlib
import importlib.util
import json
import os
import threading
from pathlib import Path
import math
import string

# ============================================================
# PRIME-ANIME
# MEMORY + FATE + STABILITY + ANIME ARENA
# ============================================================

PHASES = [
    "COLLAPSE",
    "STAGNATION",
    "EXPANSION",
    "BURST",
    "FRACTURE",
    "BALANCE",
    "RECOVERY"
]

ARCHETYPES = [
    "Wanderer",
    "Rising Star",
    "Feared Predator",
    "Arena Champion",
    "Mythic Overlord",
    "God of the Arena"
]

PERSONALITIES = [
    "Normal",
    "Aggressive",
    "Diplomatic",
    "Greedy",
    "Chaotic",
    "Desperate"
]

DOCTRINES = [
    "Raider",
    "Warlord",
    "Commander",
    "Survivor",
    "Opportunist"
]

ABILITIES = [
    "Frenzy",
    "Drain",
    "Stun Pulse",
    "Overdrive"
]

TRAVELERS = [
    "Gau",
    "AstroZero",
    "KaiPrime",
    "ZenX",
    "OrionBlade",
    "LunaBlade"
]

# ============================================================
# SCORE SWITCHES
# ============================================================

NORMAL_SCORE = True
BALANCE_SCORE = False
PREDATOR_SCORE = False
SURVIVAL_SCORE = False
INFLUENCE_SCORE = False
HATED_SCORE = False
HATRED_SCORE = False
TECHNICAL_SCORE = False
DYNASTY_SCORE = False
GENESIS_SCORE = False

GENESIS_STATS = True
LINEAGE_TRACING = True
ANCESTOR_TRACING = True
GENESIS_ARCHIVE = True
PREDATORY_ACTIVITY = False
WORLD_INFLUENCE = False
ALLIANCE_STATUS = True
BIRTH_COMPATIBILITY_STATS = False

#===========================================================
# RELATIONSHIP SCORE SWITCHES
#===========================================================

RELATIONSHIP_DATABASE = True

RELATIONSHIP_PRINTS = True

ALLIANCE_HISTORY = True
CONFLICT_HISTORY = True
BETRAYAL_HISTORY = True
REVENGE_HISTORY = True

ALLIANCE_NETWORKS = True
DEATH_CHAIN_UPDATES = True

#Experimental behaviour switches
HISTORY_BASED_TARGETING = False
RETALITATION_TARGETING = False
REVENGE_TARGETING = False


# ============================================================
# MEMORY
# ============================================================

class Memory:

    def __init__(self):
        self.fear = {}
        self.trust = {}
        self.rivalry = {}

    def ensure(self, a, b):

        self.fear.setdefault(a, {})
        self.trust.setdefault(a, {})
        self.rivalry.setdefault(a, {})

        self.fear[a].setdefault(b, 0)
        self.trust[a].setdefault(b, 0)
        self.rivalry[a].setdefault(b, 0)
        
        self.trust[a][b] = max(0,
        self.trust[a][b])

    def update(self, a, b, event):

        self.ensure(a, b)

        if event == "betrayal":
            self.fear[a][b] += 4
            self.rivalry[a][b] += 5
            self.trust[a][b] -= 8

        elif event == "ally":
            self.trust[a][b] += 5
        elif event == "rally": self.trust[a][b] +=3

        elif event == "hit":
            self.rivalry[a][b] += 2
            self.fear[a][b] += 1
            self.trust[a][b] -=2

        elif event == "support":
            self.trust[a][b] += 2

    def fear_of(self, a, b):
        return self.fear.get(a, {}).get(b, 0)

    def trust_of(self, a, b):
        return self.trust.get(a, {}).get(b, 0)

    def rivalry_of(self, a, b):
        return self.rivalry.get(a, {}).get(b, 0)

    def relationship(self, a, b):

        return (
            self.trust_of(a, b)
            - self.fear_of(a, b)
            - self.rivalry_of(a, b)
        )

#============================================================
# RELATIONSHIP DATABASE
#============================================================

class RelationshipDatabase:
    
    def __init__(self):
         
         self.history = {}
         
         self.active_alliances = {}
         
         self.alliance_history = {}
         self.rivalries = {}
         
         self.revenge = {}
         
         self.avenge = {}
    
    def ensure(self, a, b):
        
        if a == b:
            return
        
        self.history.setdefault(a, {})
        
        self.history[a].setdefault(
            b,
            {
                "attacks": 0,
                "betrayals": 0,
                "kills": 0,
                "times_fought": 0,
                "alliances_formed": 0,
                "alliances_broken": 0,
                "rallies": 0,
                "reinforcements": 0,
                "times_helped": 0,
                "revenge_attacks": 0,
                "avenge_attacks": 0,
                "last_event": None,
            }
        )
    
    #RECORD EVENT
    
    def record(self, a, b, event):
        if not RELATIONSHIP_DATABASE:
            return
        
        if a == b:
            return
        
        self.ensure(a, b)
        
        data = self.history[a][b]
        data["last_event"] = event
        
        if event == "attack":
            data["attacks"] += 1
            data["times_fought"] += 1
        
        elif event == "betrayal":
            data["betrayals"] += 1
            data["times_fought"] += 1
            
        elif event == "kill":
            data["kills"] += 1
            data["times_fought"] += 1
        
        elif event == "alliance":
            data["alliances_formed"] +=1
        
        elif event == "alliance_break":
            data["alliances_broken"] += 1
        
        elif event == "rally":
            data["rallies"] += 1
        
        elif event == "reinforcement":
            data["reinforcements"] += 1
            data["times_helped"] +=1
        
        elif event == "support":
            data["times_helped"] +=1
        
        elif event == "revenge":
            data["revenge_attacks"] += 1
        
        elif event == "avenge":
            data["avenge_attacks"] += 1
    
    #ACTIVE ALLIANCE
    
    def add_alliance(self, a, b):
        if not ALLIANCE_HISTORY:
            return
        
        self.active_alliances.setdefault(a, set())
        
        self.active_alliances.setdefault(b, set())
        
        self.active_alliances[a].add(b)
        
        self.active_alliances[b].add(a)
        
        self.record(a, b, "alliance")
        self.record(b, a, "alliance")
        
        self.alliance_history.setdefault(a, {})
        
        self.alliance_history.setdefault(b, {})
        
        self.alliance_history[a].setdefault(b, [])
        
        self.alliance_history[b].setdefault(a, [])
        
        self.alliance_history[a][b].append(
            "formed"
        )
        
        self.alliance_history[b][a].append(
            "formed"
        )
    
    #BREAK ALLIANCE
    
    def break_alliance(self, a, b, reason="broken"):
        
        if not ALLIANCE_HISTORY:
            return
        
        if a in self.active_alliances:
        
            self.active_alliances[a].discard(b)
        
        if b in self.active_alliances:
            self.active_alliances[b].discard(a)
        
        self.record(a, b, "alliance_break")
        self.record(b, a, "alliance_break")
        
        self.alliance_history.setdefault(a,{})
        
        self.alliance_history.setdefault(b, {})
        
        self.alliance_history[a].setdefault(b, [])
        
        self.alliance_history[b].setdefault(a, [])
        
        self.alliance_history[a][b].append(
            reason
        )
        
        self.alliance_history[b][a].append(
            reason
        )
    
    #RIVALRY
    
    def add_rivalry(self, a, b):
        
        if not CONFLICT_HISTORY:
            return
        
        self.rivalries.setdefault(a, set())
        self.rivalries[a].add(b)
    
    #REVENGE
    
    def mark_revenge(self, a, b):
        if not REVENGE_HISTORY:
            return
        
        self.revenge.setdefault(a, set())
        self.revenge[a].add(b)
    
    #GET HISTORY
    
    def get(self, a, b):
        
        self.ensure(a, b)
        
        return self.history[a][b]
    
    #FORMER ALLIES
    
    def allies_of(self, name):
        
        former = set()
        
        for other, data in self.history.get(name, {}).items():
            
            if data["alliances_formed"] > 0:
                if data["alliances_broken"] > 0:
                    former.add(other)
        
        return former
    
    #RIVALS OF
    
    def rivals_of(self, name):
         
        return set(
            self.rivalries.get(name, set())
        )
    
    #REVENGE TARGETS
    
    def revenge_targets_of(self, name):
        
        return set(
            self.revenge.get(name, set())
        )
        
    #DIRECT RELATIONSHIP
    
    def relationship_summary(self, a, b):
        
        data = self.get(a, b)
        
        return (
            f"{a} -> {b}: "
            f"attacks={data['attacks']} "
            f"betrayals={data['betrayals']} "
            f"kills={data['kills']} "
            f"alliances={data['alliances_formed']} "
            f"broken={data['alliances_broken']} "
            f"rallies={data['rallies']} "
            f"helped={data['times_helped']} "
            f"revenge={data['revenge_attacks']}"
        )

#=======================================================
# COMBAT TRACKER
#=======================================================

class CombatTracker:
    
    def __init__(self):
        self.history = {}
    
    def ensure(self, name):
        self.history.setdefault(
            name,
            {
                "attacks": 0,
                "hits": 0,
                "misses": 0,
                "damage_dealt": 0,
                "damage_received": 0,
                
                "kills": 0,
                "deaths": 0,
                
                "ultimates_used": 0,
                "ultimate_damage": 0,
                "ultimate_kills": 0,
                "ultimate_survives": 0,
                
                "abilities_unlocked": 0,
                "abilities_used": 0,
                
                "stun_pulses": 0,
                "successful_stuns": 0,
                "stun_damage": 0,
                "max_targets_stunned": 0,
                
                "drain_uses": 0,
                "drain_damage": 0,
                "max_targets_drained": 0,
                
                "betrayal_attacks": 0,
                "revenge_attacks": 0,
                "avenge_attacks": 0,
                
                "last_event": None, 
            }
        )
    
    def record(self, name, event, amount=0):
        self.ensure(name)
        
        data = self.history[name]
        data["last_event"] = event
        
        if event == "attack":
            data["attacks"] += 1
        
        elif event == "hit":
            data["hits"] += 1
        
        elif event == "miss":
            data["misses"] +=1
        
        elif event == "damage_dealt":
            data["damage_dealt"] += amount
        
        elif event == "damage_received":
            data["damage_received"] += amount
        
        elif event == "kill":
            data["kills"] += 1
        
        elif event == "death":
            data["deaths"] += 1
        
        elif event == "ultimate":
            data["ultimates_used"] += 1
        
        elif event == "ultimate_damage":
            data["ultimate_damage"] += amount
        
        elif event == "ultimate_kill":
            data["ultimate_kills"] += 1
        
        elif event == "ultimate_survives":
            data["ultimate_survives"] += 1
        
        elif event == "ability_unlock":
            data["abilities_unlocked"] += 1
        
        elif event == "ability_use":
            data["abilities_used"] += 1
        
        elif event == "stun_pulse":
            data["stun_pulses"] += 1
        
        elif event == "successful_stun":
            data["successful_stuns"] += 1
        
        elif event == "stun_damage":
            data["stun_damage"] += amount
        
        elif event == "max_targets_stunned":
            data["max_targets_stunned"] = max(
                data["max_targets_stunned"], amount
            )
        
        elif event == "drain":
            data["drain_uses"] += 1
        
        elif event == "drain_damage":
            data["drain_damage"] += amount
        
        elif event == "max_targets_drained":
            data["max_targets_drained"] = max(
                data["max_targets_drained"], amount
            )
        
        elif event == "betrayal_attack":
            data["betrayal_attacks"] += 1
        
        elif event == "revenge_attack":
            data["revenge_attacks"] += 1
        
        elif event == "avenge_attack":
            data["avenge_attacks"] += 1
        
    def get(self, name):
        self.ensure(name)
        return self.history[name]
    
    def summary(self, name):
        data = self.get(name)
        
        return (
            f"{name}: "
            f"attacks={data['attacks']} "
            f"hits={data['hits']} "
            f"damage={data['damage_dealt']} "
            f"taken={data['damage_received']} "
            f"kills={data['kills']} "
            f"deaths={data['deaths']} "
            f"ultimates={data['ultimates_used']} "
            f"abilities={data['abilities_used']} "
            f"stuns={data['successful_stuns']} "
            f"drain={data['drain_damage']}"
        )
            
        
#=======================================================
# GENESIS TRACKER
#=======================================================

class GenesisTracker:

    def __init__(self):
        self.records = {}
        
    def register_entity(self, entity):
        self.records[entity.name] = {
        "births_attempted": 0,
        "births_successful": 0,
        "births_failed": 0,
        "children": [],
        "parents": [],
        "partners": set(),
        "generation": 0,
        }
        
    def ensure(self, entity):
    
         if entity.name not in self.records:
             self.register_entity(entity)
             
    def record_birth_attempt(self, parent_a, parent_b):
        
        self.ensure(parent_a)
        self.ensure(parent_b)
        
        self.records[parent_a.name]["births_attempted"] += 1
        self.records[parent_b.name]["births_attempted"] += 1
        
        self.records[parent_a.name]["partners"].add(parent_b.name)
        self.records[parent_b.name]["partners"].add(parent_a.name)
        
    def record_birth_failure(self, parent_a, parent_b):
        
        self.ensure(parent_a)
        self.ensure(parent_b)
        
        self.records[parent_a.name]["births_failed"] +=1
        self.records[parent_b.name]["births_failed"] += 1
        
    def record_birth(self, parent_a, parent_b, child):
        
        self.ensure(parent_a)
        self.ensure(parent_b)
        self.ensure(child)
        
        self.records[parent_a.name]["births_successful"] +=1
        self.records[parent_b.name]["births_successful"] += 1
        
        self.records[parent_a.name]["children"].append(child.name
        )
        self.records[parent_b.name]["children"].append(child.name
        )
        
        parent_a.children.append(child.name)
        parent_b.children.append(child.name)
        child.parents = [
            parent_a.name,
            parent_b.name
        ]
        
        self.records[child.name]["parents"] = [
            parent_a.name,
            parent_b.name
        ]
        
        generation_a = self.records[parent_a.name]["generation"]
        generation_b = self.records[parent_b.name]["generation"]
        
        self.records[child.name]["generation"] = max(
            generation_a,
            generation_b
        ) +1
    
    #===========================================================
    #LINEAGE TRACING
    #===========================================================
    
    def trace_lineage(self, entity_name, depth=0, max_depth=10):
        
        if entity_name not in self.records:
            return
        
        record = self.records[entity_name]
        
        indent = "    " * depth
        
        print(
            f"{indent}+--- {entity_name} "
            f"(Gen {record['generation']})"
        )
        
        if depth >= max_depth:
            return
        
        for child_name in record["children"]:
            
            self.trace_lineage(
                child_name,
                depth + 1,
                max_depth
            )
    
    #===========================================================
    #ANCESTOR TRACING
    #===========================================================
    
    def trace_ancestors(self, entity_name, depth=0, max_depth=10):
        
        if entity_name not in self.records:
            return
        
        entity = self.records[entity_name]
        
        indent = "    " * depth
        
        print(
            f"{indent}+--- {entity_name} "
            f"(Gen {entity['generation']})"
        )
        
        if depth >= max_depth:
            return
        
        for parent_name in entity["parents"]:
            
            self.trace_ancestors(
                parent_name,
                depth + 1,
                max_depth
            )
        
# ============================================================
# ENTITY
# ============================================================

class Entity:

    def __init__(self, name):

        self.name = name

        self.energy = random.randint(70, 130)
        self.fate = random.randint(60, 140)
        self.appeal = random.randint(1, 100)

        self.kills = 0
        self.alive = True

        self.role = random.choice(ARCHETYPES)
        self.personality = random.choice(PERSONALITIES)
        self.doctrine = random.choice(DOCTRINES)

        self.size = random.choice([
            "Small",
            "Medium",
            "Large"
        ])

        self.favored_phase = random.choice(PHASES)

        self.hidden_ability = random.choice(ABILITIES)
        self.ability_active = False

        self.momentum = 0
        self.survivals = 0
        self.chaos = random.random()
        self.fame_score = 0
        self.betrayals = 0
        self.alliances = 0
        self.rallies = 0
        self.allies = set()

        self.last_target = None
        self.status = None

        self.death_cause = None
        
    #GENESIS HISTORY
    
        self.parents = []
        self.partners = set()
        self.children = []
        
        self.births_attempted = []
        self.births_successful = []
        self.births_failed = []

    # --------------------------------------------------------
    # ROLE
    # --------------------------------------------------------

    def evolve_role(self):

        if self.kills > 6:
            self.role = "God of the Arena"

        elif self.kills > 3:
            self.role = "Mythic Overlord"

        elif self.energy < 25:
            self.role = "On the Brink"

        elif self.energy > 125:
            self.role = "Arena Champion"

    # --------------------------------------------------------
    # PERSONALITY
    # --------------------------------------------------------

    def evolve_personality(self):

        if self.energy < 20:
            self.personality = "Desperate"

        elif self.kills >= 3:
            self.personality = "Aggressive"

        elif self.fate > 125 and random.random() < 0.25:
            self.personality = "Chaotic"

        elif self.fame() > 80 and random.random() < 0.25:
            self.personality = "Greedy"

        elif self.fame() > 60 and random.random() < 0.25:
            self.personality = "Diplomatic"

    # --------------------------------------------------------
    # FAME
    # --------------------------------------------------------

    def fame(self):

        return (
            50
            +self.fame_score
            +self.survivals * 100
            +self.momentum * 4
            +self.alliances * 1
            +self.rallies * 4
            -self.betrayals * 20
        )
        
    # --------------------------------------------------------
    # ALLIANCE STATE
    # --------------------------------------------------------

    def is_allied_with(self, other):

        return other.name in self.allies

    def form_alliance_with(self, other):

        self.allies.add(other.name)

    def break_alliance_with(self, other):

        self.allies.discard(other.name)

    # --------------------------------------------------------
    # STATUS
    # --------------------------------------------------------

    def status_line(self):

        line = (
            f"{self.name} "
            f"[{self.role} | "
            f"{self.personality} | "
            f"{self.size} | "
            f"{self.doctrine}] "
            f"E{self.energy} "
            f"F{self.fate:.0f} "
            f"FA{self.fame_score} "
            f"K{self.kills}"
        )
        
        if ALLIANCE_STATUS:
            line+= f" allies:{list(self.allies)}"
            
        return line


# ============================================================
# UNIVERSE
# ============================================================

class Universe:

    def __init__(self, name, seeds):

        self.name = name

        self.entities = {
            name: Entity(name)
            for name in seeds
        }

        self.memory = Memory()
        self.relationships = RelationshipDatabase()
        self.combat_tracker = CombatTracker()
        self.step = 0
        self.stability = 100.0
        self.genesis_tracker = GenesisTracker()

    # ========================================================
    # BASIC
    # ========================================================

    def alive(self):

        return [
            e for e in self.entities.values()
            if e.alive
        ]

    def weighted_choice(self, lane, actor, target, candidates, weights):
        return random.choices(candidates, weights=weights, k=1)[0]

    def pick(self):

        pool = self.alive()

        if not pool:
            return None

        return random.choice(pool)

    # ========================================================
    # STABILITY
    # ========================================================

    def update_stability(self):

        living = self.alive()

        if not living:
            self.stability = 0
            return

        total_chaos = sum(
            e.chaos
            for e in living
        )

        self.stability -= total_chaos * 0.8

        self.stability += len(living) * 0.15

        if self.stability < 20:
            self.stability += 4.0

        self.stability = max(
            0,
            min(100, self.stability)
        )

    # ========================================================
    # PHASE
    # ========================================================

    def phase(self):

        if self.stability > 85:
            return "BALANCE"

        elif self.stability > 70:
            return "EXPANSION"

        elif self.stability > 55:
            return "BURST"

        elif self.stability > 40:
            return "FRACTURE"

        elif self.stability > 25:
            return "STAGNATION"

        elif self.stability > 10:
            return "COLLAPSE"

        return "RECOVERY"

    # ========================================================
    # PHASE PRESSURE
    # ========================================================

    def phase_effects(self, weights):

        phase = self.phase()

        if phase == "BALANCE":

            weights["ally"] += 5
            weights["gather"] += 3
            weights["birth"] += 6

            weights["hit"] += 3
            weights["ultimate"] -= 2
            weights["betrayal"] -= 2

        elif phase == "EXPANSION":

            weights["travel"] += 4
            weights["birth"] += 2
            weights["gather"] += 2

        elif phase == "BURST":

            weights["travel"] += 5
            weights["birth"] += 4
            weights["ultimate"] += 2

        elif phase == "FRACTURE":

            weights["hit"] += 4
            weights["betrayal"] += 3
            weights["ultimate"] += 2

            weights["ally"] -= 1

        elif phase == "STAGNATION":

            weights["gather"] += 5
            weights["rally"] += 3

            weights["ultimate"] -= 2
            weights["betrayal"] -= 2

        elif phase == "COLLAPSE":

            weights["gather"] += 8
            weights["rally"] += 6

            weights["hit"] += 2
            weights["betrayal"] += 1
            weights["ultimate"] -= 3

        elif phase == "RECOVERY":

            weights["gather"] += 8
            weights["rally"] += 8
            weights["birth"] += 4
            weights["travel"] += 6

            weights["hit"] -= 3
            weights["ultimate"] -= 4
            weights["betrayal"] -= 3

        return {
            k: max(0.1, v)
            for k, v in weights.items()
        }

    # ========================================================
    # PHASE RESONANCE
    # ========================================================

    def phase_resonance(self, entity):

        phase = self.phase()

        if entity.favored_phase == phase:

            entity.energy += 5
            entity.momentum += 5

            print(
                f"🌌 {entity.name} resonates with "
                f"{phase} (+energy, momentum)"
            )

        if entity.size == "Large":

            if phase in ["FRACTURE", "BURST"]:
                entity.energy -= 5

                print(
                    f"⚠️ {entity.name} is destabilized "
                    f"by {phase}"
                )

        elif entity.size == "Small":

            if phase in ["BURST", "EXPANSION"]:
                entity.energy += 5

        if entity.doctrine == "Raider":

            if phase in ["BURST", "COLLAPSE"]:
                entity.energy += 3
                entity.momentum += 2

    # ========================================================
    # FATE
    # ========================================================

    def fate_shift(self, entity, amount):

        entity.fate += amount

        entity.fate = max(
            1,
            min(200, entity.fate)
        )

    def fate_chance(self, entity, base=0.5):

        modifier = (
            entity.fate - 100
        ) / 200

        return max(
            0.05,
            min(
                0.95,
                base + modifier
            )
        )

    # ========================================================
    # DEATH
    # ========================================================

    def kill(self, target, cause, killer=None):

        if not target.alive:
            return

        target.alive = False
        target.energy = 0
        target.death_cause = cause
        
        #RELATIONSHIP HISTORY
        
        if RELATIONSHIP_DATABASE:
            
            if killer:
                self.relationships.record(
                    killer.name,
                    target.name,
                    "kill"
                )
                
                self.relationships.add_rivalry(
                    killer.name,
                    target.name,
                )
            
            for agent in self.entities.values():
                if agent.name == target.name:
                    continue
                
                if target.name in agent.allies:
                    self.relationships.break_alliance(
                        agent.name,
                        target.name,
                        "death"
                    )
        
        for agent in self.entities.values():
            agent.break_alliance_with(target)

        if killer:

            killer.kills += 1
            killer.energy += random.randint(5, 12)
            killer.momentum += 3

            self.fate_shift(
                killer,
                4
            )

            print(
                f"🔥 {killer.name} gains kill momentum!"
            )

        print(
            f"💀 {target.name} has fallen! "
            f"Cause: {cause}"
        )

    # ========================================================
    # TARGET SELECTION
    # ========================================================

    def choose_target(self, actor):

        candidates = [
            e for e in self.alive()
            if e != actor
        ]

        if not candidates:
            return None

        weights = []

        for target in candidates:

            trust = self.memory.trust_of(
                actor.name,
                target.name
            )

            fear = self.memory.fear_of(
                actor.name,
                target.name
            )

            rivalry = self.memory.rivalry_of(
                actor.name,
                target.name
            )

            weight = 1.0

            # Memory
            weight += rivalry * 0.45
            weight += fear * 0.25
            weight -= trust * 0.35

            # ------------------------------------------------
            # DOCTRINE
            # ------------------------------------------------

            if actor.doctrine == "Raider":

                if target.energy < 35:
                    weight += 5

            elif actor.doctrine == "Opportunist":

                if target.energy < 45:
                    weight += 5

                if target.momentum <= 0:
                    weight += 2

            elif actor.doctrine == "Warlord":

                if target.energy + target.fame() > 140:
                    weight += 4

            elif actor.doctrine == "Commander":

                weight += target.fame() / 100

            elif actor.doctrine == "Survivor":

                if target.energy > actor.energy:
                    weight -= 2

            # ------------------------------------------------
            # HIGH KILL PRESSURE
            # ------------------------------------------------

            # A dangerous character becomes more visible.
            # But this is only a pressure, not a guaranteed
            # target selection.
            if target.kills >= 4:
                weight += 3

            elif target.kills >= 3:
                weight += 1.5

            # ------------------------------------------------
            # FATE
            # ------------------------------------------------

            weight += (
                actor.fate / 150
            )

            # ------------------------------------------------
            # RANDOMNESS
            # ------------------------------------------------

            weight += random.uniform(
                0,
                max(0.1, actor.chaos)
            )

            weights.append(
                max(0.05, weight)
            )

        return self.weighted_choice("target", actor, None, candidates, weights)

    # ========================================================
    # EVENT CHOICE
    # ========================================================

    def choose_event(self, actor, target):

        trust = self.memory.trust_of(
            actor.name,
            target.name
        )

        fear = self.memory.fear_of(
            actor.name,
            target.name
        )

        rivalry = self.memory.rivalry_of(
            actor.name,
            target.name
        )
        
        weights = {
            "hit": 18,
            "gather": 14,
            "ultimate": 8,
            "ally": 8,
            "betrayal": 8,
            "travel": 3,
            "birth": 6,
            "rally": 10
        }
        
        if actor.is_allied_with(target):
            weights["rally"] += 12
            weights["betrayal"] += 4
            weights["ally"] = 0.0
            weights["birth"] += 5
        
        else:
            weights["rally"] = 0.0
            weights["betrayal"] = 0.0

        # ----------------------------------------------------
        # MEMORY
        # ----------------------------------------------------

        weights["ally"] += trust * 2
        weights["ally"] -= rivalry * 1.5

        weights["hit"] += rivalry * 3
        weights["ultimate"] += rivalry * 2
        weights["ultimate"] += fear * 3

        weights["betrayal"] += fear * 2
        weights["betrayal"] -= trust * 3
        weights["betrayal"] += rivalry * 5

        # ----------------------------------------------------
        # DOCTRINE
        # ----------------------------------------------------

        if actor.doctrine == "Raider":

            weights["hit"] += 10
            weights["betrayal"] += 3
            weights["gather"] -= 3
            weights["birth"] += 4

        elif actor.doctrine == "Warlord":

            weights["hit"] += 5
            weights["ultimate"] += 4
            weights["birth"] += 3

        elif actor.doctrine == "Commander":

            weights["ally"] += 7
            weights["gather"] += 4
            weights["rally"] +=8
            weights["hit"] += 8

        elif actor.doctrine == "Survivor":

            weights["gather"] += 8
            weights["ally"] += 6
            weights["ultimate"] -= 2
            weights["birth"] += 1

        elif actor.doctrine == "Opportunist":

            if target.energy < 45:
                weights["hit"] += 8
                weights["ultimate"] += 5
                weights["birth"] += 4

        # ----------------------------------------------------
        # PERSONALITY
        # ----------------------------------------------------

        if actor.personality == "Aggressive":

            weights["hit"] += 7
            weights["ultimate"] += 4
            weights["rally"] +=3

        elif actor.personality == "Diplomatic":

            weights["ally"] += 8
            weights["rally"] += 8
            weights["betrayal"] -= 3
            weights["birth"] += 2

        elif actor.personality == "Greedy":

            weights["gather"] += 8
            weights["betrayal"] += 2

        elif actor.personality == "Chaotic":

            weights["hit"] += 4
            weights["betrayal"] += 5
            weights["ultimate"] += 4
            weights["travel"] += 2

        elif actor.personality == "Desperate":

            weights["gather"] += 10
            weights["ally"] += 6
            weights["betrayal"] += 4
            weights["birth"] += 4

        # ----------------------------------------------------
        # ENERGY
        # ----------------------------------------------------

        if actor.energy < 35:

            weights["gather"] += 12
            weights["ally"] += 7
            weights["betrayal"] += 3

        elif actor.energy > 120:

            weights["hit"] += 5
            weights["ultimate"] += 9

        # ----------------------------------------------------
        # FATE
        # ----------------------------------------------------

        if actor.fate > 120:

            weights["ultimate"] += 7
            weights["betrayal"] += 4
            weights["travel"] += 2
            weights["hit"] += 8

        elif actor.fate < 80:

            weights["gather"] += 5
            weights["ally"] += 5
            weights["rally"] += 5

        # ----------------------------------------------------
        # MOMENTUM
        # ----------------------------------------------------

        if actor.momentum >= 4:

            weights["hit"] += 5
            weights["ultimate"] += 3

        # ----------------------------------------------------
        # CHAOS
        # ----------------------------------------------------

        if actor.chaos > 0.7:

            weights["betrayal"] += 4
            weights["ultimate"] += 3
            weights["hit"] += 3

        # ----------------------------------------------------
        # PHASE
        # ----------------------------------------------------

        weights = self.phase_effects(weights)

        weights = {
            k: max(0.1, v)
            for k, v in weights.items()
        }

        return self.weighted_choice("event", actor, target, list(weights), list(weights.values()))

    # ========================================================
    # HIDDEN ABILITY
    # ========================================================

    def check_hidden_ability(self, entity):

        if entity.ability_active:
            return

        if (
            entity.energy < 25
            or entity.kills >= 2
            or entity.survivals >= 2
        ):

            entity.ability_active = True

            print(
                f"💥 {entity.name} unlocks "
                f"{entity.hidden_ability}!"
            )

    # ========================================================
    # ANIME MOMENT
    # ========================================================

    def anime_moment(self, entity):

        chance = 0.07

        if entity.survivals >= 2:
            chance += 0.04

        if entity.kills >= 2:
            chance += 0.03

        if random.random() < chance:

            gain = random.randint(6, 12)

            entity.energy += gain
            entity.momentum += 1

            self.fate_shift(
                entity,
                2
            )

            print(
                f"🎥 FLASHBACK: {entity.name}'s "
                f"past fuels them! "
                f"(+{gain} E)"
            )

    # ========================================================
    # DESPERATION
    # ========================================================

    def desperation(self, entity):

        if entity.energy >= 15:
            return

        if random.random() < 0.3:

            entity.energy += 10
            entity.momentum += 5

            print(
                f"🩸 {entity.name} enters "
                f"DESPERATION OVERKILL!"
            )
    
    #=======================================================
    #STUN PULSE
    #=======================================================
    
    def stun_pulse(self, actor):
        
        if not actor.ability_active:
            return
        
        if actor.hidden_ability != "Stun Pulse":
            return
        
        #Stun trigger chance
        if random.random() >= 0.30:
            return
        
        enemies = [
            entity
            for entity in self.alive()
            if entity is not actor
        ]
        
        if not enemies:
            return
        
        #PULSE RANGE
        max_targets = min(
           3,
           len(enemies)
        )
        
        target_count = random.randint(
            1,
            max_targets
        )
        
        targets = random.sample(
            enemies,
            target_count
        )
        
        print(
            f"\n⚡️ {actor.name} releases "
            f"STUN PULSE!"
        )
        
        for target in targets:
            
            energy_damage = random.randint(
                8,
                16
            )
            
            fate_damage = random.randint(
                8,
                16
            )
            
            target.energy = max(
                0,
                target.energy - energy_damage
            )
            
            target.fate = max(
                0,
                target.fate - fate_damage
            )
            
            target.status = "stunned"
            
            print(
                f"    💫 {target.name} is stunned! "
                f"-{energy_damage} E / "
                f"-{fate_damage} F"
            )
            

    # ========================================================
    # HIT
    # ========================================================

    def hit(self, actor, target):

        damage = random.randint(8, 16)
        
        reduced_damage = 0

        # Momentum creates temporary combat advantage.
        if actor.momentum >= 3:

            damage += 13
            
            if actor.size == "Medium" and random.random() < 0.30:
                actor.momentum -=1
            
                print(
                    f"🐎 {actor.name}'s medium build "
                    f" conserves attack momentum!"
            )
            
        elif target.size == "Large":
            
            if target.energy <= 50 and random.random() < 0.60:
                reduced_damage +=3
                print(
                    f"🦣 Behemoth {actor.name}"
                    f" aborbs the strike!"
                )
                damage = max(0, damage - reduced_damage)
        
            else:
                actor.momentum -= 2

            print(
                f"⚡ {actor.name} presses the attack!"
            )

        actor.energy -= 4
        actor.last_target = target.name

        # ----------------------------------------------------
        # ABILITIES
        # ----------------------------------------------------

        if actor.ability_active:

            if actor.hidden_ability == "Frenzy":
                damage += 10
                actor.momentum += 6

            elif actor.hidden_ability == "Drain":
                
                total_energy_drained = 0
                total_fate_drained = 0
                raid_count = 0
                
                #SIZE HEIRARCHY FOR RAID
                size_weights = {
                    "Small": 1,
                    "Medium": 2,
                    "Large": 3
                }
                
                for pool in self.entities.values():
                    if pool is actor or not pool.alive:
                        continue
                    
                    base_drain = random.randint(15, 25)
                    
                    if (
                        actor.size == "Small"
                        and pool.size != "Small"
                    ):
                        disparity = (
                            size_weights[pool.size]
                            -size_weights[actor.size]
                        )
                        
                        raid_multiplier = 1.0 + (disparity * 0.5)
                        energy_drain = int(
                            base_drain * raid_multiplier
                        )
                        
                        raid_count += 1
                    
                    
                    else:
                        energy_drain = base_drain
                    
                    # FATE DRAIN
                    
                    fate_drain = random.randint(6, 25)
                    
                    # APPLY DRAIN
                    pool.energy = max(
                        0, pool.energy - energy_drain
                    )
                    
                    pool.fate = max(
                        0, pool.fate - fate_drain
                    )
                    
                    actor.energy = min(
                        200, actor.energy + energy_drain
                    )
                    
                    actor.fate += fate_drain
                    total_energy_drained += energy_drain
                    total_fate_drained += fate_drain
                    
                if raid_count > 0:
                    print(
                        f"🦟 MOSQUITO RAID! "
                        f"{actor.name} siphons the mass "
                        f"of {raid_count} larger opponents!"
                    )
                    
                print(
                    f"🩸 {actor.name} Drains "
                    f"the battlefield! "
                    f"+{total_energy_drained} E / "
                    f"+{total_fate_drained} F"
                )

            elif actor.hidden_ability == "Overdrive":

                damage += 8
                actor.energy += 3

        # ----------------------------------------------------
        # SIZE
        # ----------------------------------------------------

        if actor.size == "Small":

            if random.random() < 0.20:
                damage += 6
                print(
                    f"🐇 {actor.name}'s small frame "
                    f"creates a sudden opening!"
                )

        elif actor.size == "Large":

            if random.random() < 0.10:
                damage += 3

        target.energy -= damage

        self.memory.update(
            actor.name,
            target.name,
            "hit"
        )

        self.memory.update(
            target.name,
            actor.name,
            "hit"
        )

        self.fate_shift(
            target,
            -1
        )

        self.stability_change("hit")
        
        #RELATIONSHIP HISTORY
        
        if RELATIONSHIP_DATABASE:
            
            self.relationships.record(
                actor.name,
                target.name,
                "attack"
            )
            
            self.relationships.add_rivalry(
                actor.name,
                target.name
            )

        print(
            f"⚔️ {actor.name} hits "
            f"{target.name} for {damage}"
        )

        # ----------------------------------------------------
        # DEATH
        # ----------------------------------------------------

        if target.energy <= 0:

            self.kill(
                target,
                f"Killed by {actor.name}",
                actor
            )

    # ========================================================
    # GATHER
    # ========================================================

    def gather(self, actor):

        gain = random.randint(8, 29)

        if actor.doctrine == "Raider":

            gain = random.randint(6, 11)
            actor.momentum += 1

        if actor.size == "Small":

            if random.random() < 0.15:
                gain += 4

        actor.energy += gain

        self.fate_shift(
            actor,
            random.choice([-1, 0, 1])
        )

        self.stability_change("gather")

        print(
            f"🪷 {actor.name} gathers energy from the universe"
            f"(+{gain})"
        )

    # ========================================================
    # ALLIANCE
    # ========================================================

    def ally(self, actor, target):

        actor.energy += 3
        target.energy += 3

        actor.momentum += 1
        target.momentum += 1

        self.memory.update(
            actor.name,
            target.name,
            "ally"
        )

        self.memory.update(
            target.name,
            actor.name,
            "ally"
        )

        self.fate_shift(actor, 2)
        self.fate_shift(target, 2)

        self.stability_change("ally")
        actor.alliances += 1
        target.alliances += 1
        
        actor.allies.add(target.name)
        target.allies.add(actor.name)
        
        self.relationships.add_alliance(
            actor.name,
            target.name
        )
        
        actor.fame_score += 2
        target.fame_score +=2

        print(
            f"🤝 {actor.name} forms alliance "
            f"with {target.name}"
        )

    # ========================================================
    # BETRAYAL
    # ========================================================

    def betrayal(self, actor, target):
        
        actor.betrayals += 1
        actor.fame_score -=5

        damage = random.randint(15, 28)
        
        reduced_damage = 0
        
        if target.size == "Large":
            
            if target.energy <= 50 and random.random() < 0.60:
                reduced_damage += 3
                print(
                    f"🔪 BETRAYAL!"
                    f"🦣 Behemoth {target.name}"
                    f" braces for {actor.name}'s backstab"
                    f" reduces damage to {damage}!"
                )
        damage = max(0, damage - reduced_damage)

        target.energy -= damage

        self.memory.update(
            actor.name,
            target.name,
            "betrayal"
        )

        self.memory.update(
            target.name,
            actor.name,
            "betrayal"
        )

        self.fate_shift(
            actor,
            random.choice([-2, 0, 2])
        )

        self.fate_shift(
            target,
            -3
        )

        actor.momentum += 2

        self.stability_change(
            "betrayal"
        )
        
        actor.break_alliance_with(target)
        target.break_alliance_with(actor)
        self.relationships.break_alliance(
            actor.name,
            target.name,
            "betrayal"
        )
        
        self.relationships.record(
            actor.name,
            target.name,
            "betrayal"
        )
        
        self.relationships.record(
            target.name,
            actor.name,
            "betrayal"
        )

        print(
            f"🔪 BETRAYAL! "
            f"{actor.name} backstabs "
            f"{target.name} for {damage}!"
        )

        if target.energy <= 0:

            self.kill(
                target,
                f"Betrayal by {actor.name}",
                actor
            )

    # ========================================================
    # ULTIMATE
    # ========================================================

    def ultimate(self, actor, target):

        if actor.fame_score < 10:
            return False

        if actor.fate < 80:
            return False

        damage = random.randint(25, 59)

        reduced_damage = 0

        if actor.energy < 30:
            return

        if target.size == "Large":

            if target.energy <= 70 and random.random() < 0.70:
                reduced_damage += 3
                damage = max(0, damage - reduced_damage)

            target.energy -= damage

            print(
                f"☄️ {actor.name} uses ULTIMATE!"
                f"🦣 Behemoth {target.name}"
                f" endures {damage} and stands in the aftermath"
                )

        else:

            target.energy -= damage

            print(
                f"☄️ {actor.name} uses ULTIMATE!"
                f"🩻 {target.name} takes {damage}"
            )

        if target.energy <= 0:

            self.kill(
                target,
                f"💀 {target.name} has fallen to"
                f" {actor.name}'s Ultimate!",
                actor
            )

            return

        actor.energy -= 30
        actor.momentum += 4

        # New engine's fate-based survival mechanic.
        power = (
            random.random()
            + actor.energy / 200
        )

        survival_bonus = (
            target.fate - 100
                ) / 250

        power -= survival_bonus

        self.stability_change(
            "ultimate"
        )

        if power > 0.9:

            self.kill(
                target,
                f"☠️ {target.name} died in the aftermath!"
                f" Ultimate wipe by {actor.name}",
                actor
            )

            return

        else:

            target.survivals += 1

            self.fate_shift(
                target,
                3
            )

            target.fame_score += 8

            print(
                f"🐦‍🔥 {target.name} survives "
                f"the ultimate!"
            )       

    # ========================================================
    # RALLY
    # ========================================================

    def rally(self, actor):

        actor.energy += 5
        actor.momentum += 2

        print(
            f"🌐 {actor.name} rallies allies!"
        )

        allies = [
            e for e in self.alive()
            if e != actor
            and actor.is_allied_with(e)
        ]

        if not allies:
            return

        # Memory influences who receives support.
        weights = []

        for ally in allies:

            trust = self.memory.trust_of(
                actor.name,
                ally.name
            )

            weight = 1 + trust * 2

            # Characters with high kills are attractive
            # allies because they provide battlefield power.
            if ally.kills >= 2:
                weight += 3

            weights.append(
                max(0.1, weight)
            )

        chosen = self.weighted_choice("support", actor, None, allies, weights)

        support = random.randint(5, 10)

        chosen.energy += support
        chosen.momentum += 2

        self.memory.update(
            actor.name,
            chosen.name,
            "support"
        )

        self.memory.update(
            chosen.name,
            actor.name,
            "support"
        )
        
        self.relationships.record(
            actor.name,
            chosen.name,
            "rally"
        )
        
        self.relationships.record(
            actor.name,
            chosen.name,
            "reinforcement"
        )
        
        self.relationships.record(
            actor.name,
            chosen.name,
            "support"
        )
        
        actor.rallies += 1
        actor.fame_score += 3
        chosen.fame_score += 2

        print(
            f"🤝 {actor.name} reinforces "
            f"{chosen.name} (+{support})"
        )
    # ========================================================
    # BIRTH COMPATIBILITY
    # ========================================================

    def birth_compatibility(self, a, b):

        score = 50

        # Personality compatibility
        if a.personality == b.personality:
            score += 15
        else:
            score -= 5

        # Doctrine compatibility
        if a.doctrine == b.doctrine:
            score += 15
        else:
            score -= 5

        # Size compatibility
        if a.size == b.size:
            score += 5
        else:
            score += 2

        # Favored phase compatibility
        if a.favored_phase == b.favored_phase:
            score += 10

        # Hidden ability compatibility
        if a.hidden_ability == b.hidden_ability:
            score += 5

        return max(0, min(100, score))
    
    #===================================================
    # BIRTH TYPE SELECT
    #===================================================
    
    def choose_birth_type(self):
        
        birth_types = [
            "Natural",
            "Arranged",
            "Chance",
            "Influential",
            "Alliance",
            "Clone",
            "Homunculus",
            "Star-Crossed",
        ]
        
        return random.choice(birth_types)
        
    #===================================================
    # BIRTH PARENT SELECTION
    #===================================================
    
    def choose_birth_parents(self, birth_type, actor):
        
        living = [
            e for e in self.alive() if e != actor
        ]
        
        if len(living) < 2:
            return None, None
        
        if birth_type == "Natural":
            return actor, random.choice(living)
        
        elif birth_type == "Chance":
            
            return tuple(
                random.sample(living, 2)
            )
        
        elif birth_type == "Arranged":
            
            candidates = [
                e for e in living 
                if e != actor
            ]
            
            if len(candidates) < 2:
                return None, None
            
            a = random.choice(candidates)
            
            remaining = [
                e for e in candidates
                if e != a
            ]
            
            b = random.choice(remaining)
            
            return a, b
        
        elif birth_type == "Influential":
            
            candidates = [
                e for e in living 
                if e != actor
            ]
            
            if len(candidates) < 2:
                return None, None
            influence = actor.fame()
            
            if influence > 100:
                candidates = sorted(
                    candidates,
                    key=lambda e: e.fame(),
                    reverse=True
                )
            a, b = random.sample(
                candidates,
                2
            )
            
            return a, b
        
        elif birth_type == "Alliance":
            
            candidates = [
                e for e in living
                if len(e.allies) > 0
            ]
            
            if not candidates:
                return None, None
            a = random.choice(candidates)
            
            remaining = [
                e for e in candidates
                if e != a and a.name in e.allies
            ]
            
            if not (remaining):
                return None, None
            b = random.choice(remaining)
            
            return a, b
            
        return None, None
    # ========================================================
    # BIRTH
    # ========================================================

    def birth(self, actor):
        
        birth_type = self.choose_birth_type()
        
        # CLONE BIRTH
        
        if birth_type == "Clone":
            return self.clone_birth(actor)
        
        # PARTNERED BIRTHS
        
        a, b = self.choose_birth_parents(
            birth_type,
            actor
        )
        
        if a is None or b is None:
            return
        
        if GENESIS_STATS:
            self.genesis_tracker.record_birth_attempt(a, b)
        
        compatibility = self.birth_compatibility(
            a,
            b
        )

        # Compatibility influences birth chance,
        # but never completely determines it.
        birth_chance = 20 + (
            compatibility * 0.6
        )

        # Small random spike allows unlikely
        # pairings to succeed anyway.
        if random.random() < 0.05:
            birth_chance += 35

        birth_chance = min(
            95,
            birth_chance
        )

        if random.random() * 100 > birth_chance:
            
            if GENESIS_STATS:
                self.genesis_tracker.record_birth_failure(a, b)
            print(
                f"👻 BIRTH FAILED: "
                f"{a.name} & {b.name} "
                f"(Compatibility {compatibility}/100)"
            )
            return
            
        name = (
            a.name[:2]
            + b.name[-2:]
            + random.choice(string.ascii_lowercase))

        base_name = name
        suffix = 1
        while name in self.entities:
            name = base_name + str(suffix)
            suffix += 1

        child = Entity(name)

        child.energy = (
            a.energy + b.energy
        ) // 2

        child.fate = (
            a.fate + b.fate
        ) // 2

        child.chaos = (
            a.chaos + b.chaos
        ) / 2

        # Traits inherit probabilistically.
        child.size = random.choice([
            a.size,
            b.size,
            random.choice([
                "Small",
                "Medium",
                "Large"
            ])
        ])

        child.personality = random.choice([
            a.personality,
            b.personality,
            random.choice(PERSONALITIES)
        ])

        child.doctrine = random.choice([
            a.doctrine,
            b.doctrine,
            random.choice(DOCTRINES)
        ])

        child.favored_phase = random.choice([
            a.favored_phase,
            b.favored_phase,
            random.choice(PHASES)
        ])

        child.hidden_ability = random.choice([
            a.hidden_ability,
            b.hidden_ability,
            random.choice(ABILITIES)
        ])

        child.fate += random.randint(
            -8,
            8
        )

        child.fate = max(
            1,
            min(200, child.fate)
        )

        self.entities[name] = child
        if GENESIS_STATS:
            
            self.genesis_tracker.record_birth(
            a,
            b,
            child
        )

        self.stability_change(
            "birth"
        )

        print(
            f"👶 {name} born from "
            f"{a.name} & {b.name}"
        )
        
        print(
            f"🧸 Birth Type: {birth_type}"
        )
        
        print(
            f"🎭 Initiator: "
            f"{actor.name}"
        )
        
        print(
            child.status_line()
        )
    
    #===================================================
    # CLONE BIRTH
    #===================================================
    
    def clone_birth(self, actor):
        # CLONE PREREQUISITES
        if actor.energy < 100:
            return False
        
        if actor.fate < 100:
            return False
        
        # CREATE CLONE NAME
        name = (
            actor.name
            + "Clone"
        )
        
        while name in self.entities:
            name += random.choice(string.ascii_lowercase)
        
        # CREATE NEW ENTITY
        clone = Entity(name)
        
        # DIRECT INHERITANCE
        clone.energy = actor.energy
        clone.fate = actor.fate
        clone.chaos = actor.chaos
        
        clone.size = actor.size
        clone.personality = actor.personality
        clone.doctrine = actor.doctrine
        clone.favored_phase = actor.favored_phase
        clone.hidden_ability = actor.hidden_ability
        
        # RECORD DONOR AS PARENT
        clone.parents = [actor.name]
        
        # REGISTER CLONE WITH DONOR
        
        actor.children.append(clone.name)
        
        #GENESIS TRACKER
        
        if GENESIS_STATS:
            self.genesis_tracker.ensure(actor)
            self.genesis_tracker.ensure(clone)
            
            self.genesis_tracker.records[actor.name]["children"].append(
                clone.name
            )
            
            parent_generation = (
            self.genesis_tracker.records[actor.name]["generation"]
            )
            
            self.genesis_tracker.records[clone.name]["generation"] = (
                parent_generation + 1
            )
        
        # ADD CLONE TO SIM
        self.entities[name] = clone
        
        # BIRTH AFFECT STABILITY
        self.stability_change("birth"
        )
        
        print(
            f"🧑‍🤝‍🧑 {name} cloned from "
            f"{actor.name}"
        )
        
        print(
            "\n🧸 Birth Type:🧪 Clone"
        )
        
        print(
            f"💦 Donor: "
            f" {actor.name}"
        )
        
        print(
            clone.status_line()
        )
        
        return True

    # ========================================================
    # TRAVEL
    # ========================================================

    def travel(self):

        name = random.choice(
            TRAVELERS
        )

        if name in self.entities:
            return

        self.entities[name] = Entity(name)

        self.stability_change(
            "travel"
        )

        print(
            f"🌍 TRAVEL: {name} enters!"
        )

    # ========================================================
    # STABILITY EVENT EFFECT
    # ========================================================

    def stability_change(self, event):

        effects = {
            "ally": 0.8,
            "rally": 1.8,
            "gather": -0.8,
            "birth": 1.4,
            "travel": 4.1,
            "hit": 0.8,
            "betrayal": -1.2,
            "ultimate": -1.5
        }

        self.stability += effects.get(
            event,
            0
        )

        self.stability = max(
            0,
            min(100, self.stability)
        )

    # ========================================================
    # DRIFT
    # ========================================================

    def drift(self):

        for entity in self.alive():

            entity.evolve_role()
            entity.evolve_personality()

            entity.chaos += random.uniform(
                -0.02,
                0.05
            )

            entity.chaos = max(
                0,
                min(1, entity.chaos)
            )

            if random.random() < 0.35:

                self.fate_shift(
                    entity,
                    random.choice([
                        -2, -1, 0, 1, 2
                    ])
                )

            entity.momentum = max(
                0,
                min(10, entity.momentum)
            )

    # ========================================================
    # STEP
    # ========================================================

    def step_run(self):

        self.update_stability()

        phase = self.phase()

        print(
            f"\n🎬 STEP {self.step} | "
            f"{phase} | "
            f"STABILITY {self.stability:.1f}"
        )

        self.drift()

        actions = random.randint(
            5,
            9
        )

        for _ in range(actions):

            if len(self.alive()) <= 1:
                break

            actor = self.pick()

            if not actor:
                break

            self.phase_resonance(actor)
            self.check_hidden_ability(actor)
            self.desperation(actor)
            self.anime_moment(actor)

            # STUN CHECK
            
            if actor.status == "stunned":
                if random.random() < 0.30:
                    actor.status = None
                    print(
                        f"✨️ {actor.name} breaks free "
                        f"of stun!"
                    )
                
                else:
                    
                    print(
                        f"💫 {actor.name} is stunned "
                        f"and cannot move!"
                    )
                    
                    continue
            
            # STUN PULSE
            
            self.stun_pulse(actor)
            
            target = self.choose_target(actor)
            
            if not target:
                continue
            
            event = self.choose_event(
                actor,
                target
            )
            
            if event == "hit":
                self.hit(actor, target)
            
            elif event == "gather":
                self.gather(actor)
            
            elif event == "ultimate":
                self.ultimate(actor, target)
            
            elif event == "ally":
                self.ally(actor, target)
            
            elif event == "betrayal":
                self.betrayal(actor, target)
            
            elif event == "rally":
                self.rally(actor)
            
            elif event == "birth":
                self.birth(actor)
            
            elif event == "travel":
                self.travel()
            
            if actor.alive:
                actor.energy = max(
                    0,
                    min(200,
                    actor.energy)
                )
                
                actor.evolve_role()
                actor.evolve_personality()
                
                print(
                    actor.status_line()
                )
        
        self.step += 1
    #=======================================================
    #GENESIS CONTROL PANEL
    #=======================================================
    
    def genesis_control_panel(self):

        while True:

            print("\n🧬 GENESIS ARCHIVE\n")
            print("1. Trace descendants")
            print("2. Trace ancestors")
            print("3. Search character")
            print("0. Back")

            choice = input("\nChoose: ").strip()

            if choice == "1":

                name = input(
                    "\nEnter character name: "
                ).strip()

                if name in self.genesis_tracker.records:

                    self.genesis_tracker.trace_lineage(
                        name
                    )

                else:

                    print(
                        "\n❌ Character not found."
                    )

            elif choice == "2":

                name = input(
                    "\nEnter character name: "
                ).strip()

                if name in self.genesis_tracker.records:

                    self.genesis_tracker.trace_ancestors(
                        name
                    )

                else:

                    print(
                        "\n❌ Character not found."
                    )

            elif choice == "3":

                name = input(
                    "\nEnter character name: "
                ).strip()

                if name in self.genesis_tracker.records:

                    record = (
                        self.genesis_tracker.records[name]
                    )

                    print(
                        f"\n🔎 {name}\n"
                    )

                    print(
                        f"Generation: "
                        f"{record['generation']}"
                    )

                    print(
                        f"Parents: "
                        f"{record['parents']}"
                    )

                    print(
                        f"Children: "
                        f"{record['children']}"
                    )

                    print(
                        f"Partners: "
                        f"{list(record['partners'])}"
                    )

                    print(
                        f"Birth attempts: "
                        f"{record['births_attempted']}"
                    )

                    print(
                        f"Successful births: "
                        f"{record['births_successful']}"
                    )

                    print(
                        f"Failed births: "
                        f"{record['births_failed']}"
                    )

                else:

                    print(
                        "\n❌ Character not found."
                    )

            elif choice == "4":

                print(
                    "\n🧬 Leaving Genesis Archive.\n"
                )

                break

            else:

                print(
                    "\n❌ Invalid choice."
                )
    
    #=======================================================
    # RELATIONSHIP CONTROL PANEL
    #=======================================================
    
    def relationship_control_panel(self):
        
        while True:
            
            print("\n🤝 RELATIONSHIP DATABASE\n")
            
            print("1. Search Character")
            print("2. Veiw Active Allies")
            print("3. Veiw Rivalries")
            print("4. Veiw Revenge")
            print("0. Back")
            
            choice = input("\nChoose: ").strip()
            
            if choice == "1":
            
                name = input(
                    "\nEnter character name: "
                ).strip()
                
                if name in self.relationships.history:
                    
                    data = (
                        self.relationships.history[name]
                    )
                    
                    print(
                        f"\n🔎 RELATIONSHIP RECORD: {name}\n"
                    )
                    
                    for other, stats in data.items():
                        print(
                            f"{other} | "
                            f"Attacks{stats['attacks']} | "
                            f"Fought{stats['times_fought']} | "
                            f"Betrayals{stats['betrayals']} | "
                            f"Kills{stats['kills']} | "
                            f"Alliances{stats['alliances_formed']} | "
                            f"Broken{stats['alliances_broken']} | "
                            f"Rallies{stats['rallies']} | "
                            f"Helped{stats['times_helped']} | "
                            f"Revenge{stats['revenge_attacks']}"
                        )
                else:
                    print(
                        "\n❌️ Character not found."
                    )
            
            elif choice == "2":
                
                name = input(
                    "\nEnter character name: "
                ).strip()
                
                if name not in self.relationships.history:
                    
                    print(
                        "\n❌️ Character not found."
                    )
                
                else:
                    
                    allies = (
                        self.relationships.allies_of(name)
                    )
                    
                    print(
                        f"🤝 ACTIVE ALLIES: {name}\n"
                    )
                    
                    if allies:
                        
                        for ally in allies:
                            print(
                                f" • {ally}"
                            )
                    
                    else:
                        
                        print(
                            "\n.   No Active Direct Alliances."
                        )
            
            elif choice == "3":
                
                name = input(
                    "\nEnter character name: "
                ).strip()
                
                if (
                    name not in self.relationships.history
                    and name not in self.relationships.rivalries
                ):
                    
                    print(
                        "\n❌️ Character not found."
                    )
                
                else:
                    
                    rivals = (
                        self.relationships.rivals_of(name)
                    )
                    
                    print(
                        "\n⚔️ RIVALRIES: {name}\n"
                    )
                    
                    if rivals:
                        
                        for rival in rivals:
                            print(
                                f" • {rival}"
                            )
                    
                    else:
                        
                        print(
                            "\n.   No recorded rivalries."
                        )
            
            elif choice == "4":
                
                name = input(
                    "\nEnter character name: "
                ).strip()
                
                if (
                    name not in self.relationships.history
                    and name not in self.relationships.revenge
                ):
                    
                    print(
                        "\n❌️ Character not found."
                    )
                
                else:
                    
                    targets = (
                        self.relationships.revenge_targets_of(
                        name
                    )
                )
                
                print(
                    f"\n🔥 REVENGE TARGETS: {name}\n"
                )
                
                if targets:
                    
                    for target in targets:
                        
                        print(
                            f" • {target}"
                        )
                        
                else:
                    
                    print(
                        "\n.   No recorded revenge targets."
                    )
            
            elif choice == "0":
                
                print("\n👋 Leaving Relationship Database.\n"
                )
                
                break
            
            else:
                
                print("\n❌️ Invalid Choice."
                )
    
    #=======================================================
    # SCORE CONSOLE
    #=======================================================
    
    def score_control_panel(self):
        
        while True:
            
            print("\n📊 SCORE ARCHIVE\n")
            print("1. Character Scores")
            print("2. Compare Characters")
            print("3. Score History")
            print("4. Combat Scores")
            print("5. Survival Scores")
            print("6. Alliance Scores")
            print("7. Dynasty Scores")
            print("8. Conquest Scores")
            print("0. Back")
            
            choice = input("\nChoose: ").strip()
            
            if choice == "0":
                
                print(
                    "\n📊 Leaving Score Archive.\n"
                )
                
                break
            
            else:
                
                print(
                    "\n❌️ Invalid Choice."
                )
    #=======================================================
    # MASTER CONSOLE
    #=======================================================
    
    def master_control_panel(self):
        
        while True:
            
            print("\n🎑 PRIME CONTROL PANEL\n")
            print("1. 🧬 Genesis Archive")
            print("2. 🤝 Relationship Database")
            print("3. 📊 Final Scores")
            print("0. 🚪 Exit")
            
            choice = input("\nChoose: ").strip()
            
            if choice == "1":
                self.genesis_control_panel()
            
            elif choice == "2":
                
                self.relationship_control_panel()
            
            elif choice == "0":
                
                print("\n🎑 Leaving Prime Control Panel.\n"
                )
                
                break
            
            else:
                
                print(
                    "\n❌️ Invalid Choice."
                )
            
    # ========================================================
    # RUN
    # ========================================================

    def run(self, steps=60):

        for _ in range(steps):

            if len(self.alive()) <= 1:
                break

            self.step_run()

        print(
            "\n🏁 FINAL STATE\n"
        )

        for entity in self.entities.values():

            state = (
                "ALIVE"
                if entity.alive
                else f"DEAD ({entity.death_cause})"
            )

            print(
                f"{entity.name} | "
                f"{entity.role} | "
                f"{entity.personality} | "
                f"{entity.size} | "
                f"{entity.doctrine} | "
                f"E{entity.energy} "
                f"F{entity.fate:.0f} "
                f"K{entity.kills} | "
                f"{state}"
            )
            
            # ====================================================
        # GENESIS
        # ====================================================

        if GENESIS_STATS:

            print("\n🧬 GENESIS STATS\n")

            for entity in self.entities.values():

                record = self.genesis_tracker.records.get(
                    entity.name
                )

                if not record:
                    continue

                print(
                    f"{entity.name} | "
                    f"Generation {record['generation']} | "
                    f"Attempts {record['births_attempted']} | "
                    f"Successful {record['births_successful']} | "
                    f"Failed {record['births_failed']} | "
                    f"Children {len(record['children'])} | "
                    f"Partners {len(record['partners'])}"
                )

                if record["children"]:
                    print(
                        f"   👶 Children: "
                        f"{record['children']}"
                    )

                if record["partners"]:
                    print(
                        f"   💞 Partners: "
                        f"{list(record['partners'])}"
                    )
        
        #===================================================
        #LINEAGE TRACING
        #===================================================
        
        if LINEAGE_TRACING:
            print("\n🧬 LINEAGE TEST\n")
            self.genesis_tracker.trace_lineage("LunaBlade")
            
        # ====================================================
        # FINAL SCORES
        # ====================================================

        print("\n🏆 FINAL SCORES\n")

        final_scores = []

        for entity in self.entities.values():

            score = (
                entity.energy
                + entity.fate
                + entity.fame()
                + (entity.kills * 50)
                + (125 if entity.alive else 0)
            )

            final_scores.append(
                (score, entity)
            )

        # Highest score first
        final_scores.sort(
            key=lambda x: x[0],
            reverse=True
        )

        for rank, (score, entity) in enumerate(
            final_scores,
            1
        ):

            state = (
                "ALIVE"
                if entity.alive
                else f"DEAD ({entity.death_cause})"
            )

            print(
                f"{rank:02d}. "
                f"{entity.name} | "
                f"Score {score:.0f} | "
                f"E{entity.energy} "
                f"F{entity.fate:.0f} "
                f"FA{entity.fame():.0f} "
                f"K{entity.kills} | "
                f"{state}"
            )


# ============================================================
# BOOT
# ============================================================

seed = [
    "Aiko",
    "Ren",
    "Mira",
    "Kiro",
    "Sora",
    "Yui",
    "Nova",
    "Zane",
    "NeoX"
]

# ============================================================
# PRIME BATTLE 02: native Research44 + Nexus, standalone game engine
# ============================================================
BATTLE_VERSION = '0.2.0'
SCHEMA = 'prime-battle/1'
_random_module = random
_rng_lock = threading.RLock()

@contextlib.contextmanager
def rng_scope(rng):
    # Legacy methods use the module's random name; scope it to one battle.
    global random
    with _rng_lock:
        previous = random
        random = rng
        try:
            yield
        finally:
            random = previous

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)

def digest(value):
    return hashlib.sha256(canonical(value).encode('utf-8')).hexdigest()

def encode(value):
    if isinstance(value, set):
        return {'$set': sorted(value)}
    if isinstance(value, tuple):
        return {'$tuple': [encode(x) for x in value]}
    if isinstance(value, list):
        return [encode(x) for x in value]
    if isinstance(value, dict):
        return {k: encode(v) for k,v in value.items()}
    return value

def decode(value):
    if isinstance(value, list): return [decode(x) for x in value]
    if isinstance(value, dict):
        if set(value)=={'$set'}: return set(value['$set'])
        if set(value)=={'$tuple'}: return tuple(decode(x) for x in value['$tuple'])
        return {k:decode(v) for k,v in value.items()}
    return value

class NativeRouteBridge:
    """Read-only sampling of actual EIE motion witnesses via Stage43's API.
    EIE must be supplied by the caller. Route-to-game mapping is authored,
    not an EIE proof about behaviour or a replacement random generator.
    """
    def __init__(self, engine, engine_id='external-EIE'):
        self.engine = engine
        self.engine_id = engine_id
        self.cursor = 0
        self.errors = 0
        self.seen = set()
        self.records = []
        self.metadata = {}
    def poll(self, budget=64):
        end = min(len(self.engine.proofs), self.cursor + budget)
        while self.cursor < end:
            p = self.cursor; self.cursor += 1
            try:
                r = self.engine.proofs[p]
                if r[2][0] != 'P': continue
                # coordinate_from validates endpoint AND native trace via motion.
                coord = self.engine.coordinate_from(p)
                if coord != ('coordinate', r[4]): raise ValueError('endpoint mismatch')
                if self.engine.route_apply(p, ('coordinate', r[3])) != coord:
                    raise ValueError('route application mismatch')
                identity = digest(encode([r[3],r[4],r[5],r[6]]))
                if identity in self.seen: continue
                self.seen.add(identity)
                self.records.append({'source':self.engine_id,'proof':p,'route':identity,
                                     'program':encode(r[5]),'start':encode(r[3]),'end':encode(r[4]),
                                     'native_replay':'matched'})
            except Exception:
                self.errors += 1
        return len(self.records)
    def suggestion(self, context, options, used, serial=0):
        if not self.records or not options: return None,None
        # Game-side interpretation: use the witnessed route as a deterministic
        # exploration signpost, not an entropy source or mathematical proof of behaviour.
        record = self.records[serial % len(self.records)]
        candidates = sorted(options, key=lambda x:(used.get(x,0),x))
        least = used.get(candidates[0],0)
        candidates = [x for x in candidates if used.get(x,0)==least]
        index = int(digest([record['route'],context])[:12],16) % len(candidates)
        return candidates[index],record

class ArchivedRouteBridge(NativeRouteBridge):
    def __init__(self, records, metadata):
        self.records=records; self.metadata=metadata; self.errors=0
    def poll(self, budget=64): return len(self.records)


class BattleEngine(Universe):
    def __init__(self, name='Prime Battle', seeds=None, seed_value=43, adaptive=True, bridge=None, encounter='arena'):
        self.rng = _random_module.Random(seed_value)
        self.seed_value = seed_value
        self.adaptive = adaptive
        self.bridge = bridge
        self.encounter = encounter
        self.knowledge = {}
        self.choice_counts = {}
        self.choices = []
        self.events = []
        self._pending = None
        self._event_context = None
        with rng_scope(self.rng):
            super().__init__(name, seeds if seeds is not None else seed)
        for entity in self.entities.values(): self.genesis_tracker.ensure(entity)
    def _context(self, lane, actor, target):
        # Coarse contexts allow knowledge to transfer between characters/encounters.
        energy = 'low' if actor.energy < 35 else 'high' if actor.energy > 120 else 'mid'
        relation = 'none' if target is None else 'ally' if actor.is_allied_with(target) else 'other'
        return '|'.join([lane,self.phase(),actor.doctrine,actor.personality,energy,relation])
    def _eligible(self, actor, target, event):
        if not actor.alive: return False
        if event == 'gather': return True
        if event == 'hit': return actor.energy >= 4 and target.alive
        if event == 'ultimate': return actor.energy >= 30 and actor.fate >= 80 and actor.fame_score >= 10 and target.alive
        if event == 'ally': return target.alive and not actor.is_allied_with(target)
        if event == 'betrayal': return target.alive and actor.is_allied_with(target)
        if event == 'rally': return any(e.alive and actor.is_allied_with(e) for e in self.entities.values())
        if event == 'travel': return any(n not in self.entities for n in TRAVELERS) and self.encounter != 'boss'
        if event == 'birth': return len(self.alive()) >= 3 and len(self.entities)<80 and self.encounter != 'boss'
        return False
    def weighted_choice(self, lane, actor, target, candidates, weights):
        context = self._context(lane,actor,target)
        names = [x.name if isinstance(x,Entity) else x for x in candidates]
        allowed = [i for i,x in enumerate(names) if lane!='event' or self._eligible(actor,target,x)]
        if not allowed: raise ValueError('no eligible choices')
        stats = self.knowledge.get(context,{})
        counts = self.choice_counts.setdefault(context,{})
        proposal,evidence = (None,None)
        if self.bridge is not None and self.adaptive:
            proposal,evidence = self.bridge.suggestion(context,[names[i] for i in allowed],counts,len(self.choices))
        adjusted = [0.0]*len(names)
        for i in allowed:
            base = float(weights[i]); stat = stats.get(names[i],{})
            n = stat.get('count',0); total = stat.get('reward',0.0)
            # Bounded experience and novelty terms; all eligible actions remain possible.
            factor = 1.0
            if self.adaptive:
                factor += 0.20/(1+counts.get(names[i],0))
                if lane=='event': factor += 0.30 * total/(n+3)
                if names[i] == proposal: factor += 0.15
            adjusted[i] = max(0.05,base)*factor
        draw = self.rng.random()*sum(adjusted)
        accum = 0.0; selected=allowed[-1]
        for i in allowed:
            accum+=adjusted[i]
            if draw < accum: selected=i; break
        record={'step':self.step,'lane':lane,'actor':actor.name,'target':target.name if target else None,
                'context':context,'options':names,'base':list(weights),'weights':adjusted,
                'eligible':[names[i] for i in allowed],'draw':draw,'chosen':names[selected],
                'native_proposal':proposal,'native_witness':evidence if proposal is not None else None}
        record['id']=len(self.choices); self.choices.append(record)
        counts[names[selected]]=counts.get(names[selected],0)+1
        if lane=='event': self._pending=record
        return candidates[selected]
    def _snapshot(self):
        return {n:{'energy':e.energy,'fate':e.fate,'alive':e.alive,'momentum':e.momentum,
                   'allies':sorted(e.allies),'ability':e.hidden_ability if e.ability_active else None,
                   'role':e.role,'parents':list(e.parents),'status':e.status} for n,e in self.entities.items()}
    def _execute(self, actor, target, event):
        before=self._snapshot(); stability=self.stability
        if event in ('gather','rally','birth'): getattr(self,event)(actor)
        elif event=='travel': self.travel()
        else: getattr(self,event)(actor,target)
        after=self._snapshot(); a0=before[actor.name]; a1=after[actor.name]
        # Authored game reward, measured from actual state changes; not EIE arithmetic.
        reward=(a1['energy']-a0['energy'])/40 + (a1['fate']-a0['fate'])/40
        if event in ('ally','rally'): reward += (len(a1['allies'])-len(a0['allies']))*.25
        if event in ('hit','ultimate','betrayal'):
            t0=before[target.name]; t1=after[target.name]
            reward += (t0['energy']-t1['energy'])/80
        reward += (self.stability-stability)/20
        if not a1['alive']: reward-=1
        if before==after and stability==self.stability: reward=-.25
        reward=max(-1.0,min(1.0,reward))
        rec=self._pending; self._pending=None
        if rec is not None:
            row=self.knowledge.setdefault(rec['context'],{}).setdefault(event,{'count':0,'reward':0.0})
            row['count']+=1; row['reward']+=reward
            rec['outcome_reward']=reward
        if actor.alive:
            actor.energy=max(0,min(200,actor.energy)); actor.evolve_role(); actor.evolve_personality()
        self.events.append({'id':len(self.events),'step':self.step,'type':event,'actor':actor.name,
                            'target':target.name,'choice_id':rec['id'] if rec else None,'reward':reward,
                            'before':before,'after':self._snapshot(),'stability':self.stability,
                            'animation':{'recipe':event,'actor':actor.name,'target':target.name}})
    def step_run(self):
        with rng_scope(self.rng):
            if self.bridge is not None: self.bridge.poll()
            self.update_stability(); self.drift()
            print(f'\n🎬 STEP {self.step} | {self.phase()} | STABILITY {self.stability:.1f}')
            for _ in range(self.rng.randint(5,9)):
                if len(self.alive())<=1: break
                actor=self.pick()
                pre=self._snapshot()
                self.phase_resonance(actor); self.check_hidden_ability(actor); self.desperation(actor); self.anime_moment(actor)
                if actor.status=='stunned':
                    if self.rng.random()<.30: actor.status=None; print(f'✨ {actor.name} breaks free of stun!')
                    else:
                        if pre!=self._snapshot():
                            self.events.append({'id':len(self.events),'step':self.step,'type':'prelude','actor':actor.name,'before':pre,'after':self._snapshot(),'animation':{'recipe':'stunned','actor':actor.name}})
                        continue
                self.stun_pulse(actor)
                if pre!=self._snapshot():
                    self.events.append({'id':len(self.events),'step':self.step,'type':'prelude','actor':actor.name,
                                        'before':pre,'after':self._snapshot(),'animation':{'recipe':'phase_or_ability','actor':actor.name}})
                target=self.choose_target(actor)
                if target is None: continue
                self._execute(actor,target,self.choose_event(actor,target))
                print(actor.status_line())
            self.step+=1
    def advance(self, steps=1):
        for _ in range(steps):
            if len(self.alive())<=1: break
            self.step_run()
        return self.summary()
    def summary(self):
        return {'schema':SCHEMA,'version':BATTLE_VERSION,'encounter':self.encounter,'name':self.name,
                'step':self.step,'phase':self.phase(),'stability':self.stability,
                'living':[e.name for e in self.alive()],'population':len(self.entities),
                'choices':len(self.choices),'events':len(self.events),'learned_contexts':len(self.knowledge),
                'observed_actions':sum(v['count'] for group in self.knowledge.values() for v in group.values()),
                'native_witness_choices':sum(c['native_witness'] is not None for c in self.choices),
                'native_connection':('archived_evidence' if isinstance(self.bridge,ArchivedRouteBridge) else 'verified_snapshot') if self.bridge else 'offline',
                'native_pool':len(self.bridge.records) if self.bridge else 0,
                'native_metadata':self.bridge.metadata if self.bridge else None}
    def export_events(self, after=-1):
        return {'schema':SCHEMA,'version':BATTLE_VERSION,'summary':self.summary(),
                'events':[e for e in self.events if e['id']>after],
                'characters':self._snapshot()}
    def state(self):
        return encode({'schema':SCHEMA,'version':BATTLE_VERSION,'name':self.name,'encounter':self.encounter,
                       'adaptive':self.adaptive,'seed_value':self.seed_value,'step':self.step,'stability':self.stability,
                       'rng':self.rng.getstate(),'entity_order':list(self.entities),'entities':{n:vars(e) for n,e in self.entities.items()},
                       'memory':vars(self.memory),'relationships':vars(self.relationships),
                       'combat_tracker':vars(self.combat_tracker),'genesis_tracker':vars(self.genesis_tracker),
                       'knowledge':self.knowledge,'choice_counts':self.choice_counts,'choices':self.choices,'events':self.events,
                       'native_archive':{'records':self.bridge.records,'metadata':self.bridge.metadata} if self.bridge else None})
    def save(self,path):
        state=self.state(); atomic_json(path,{'sha256':digest(state),'state':state})
    @classmethod
    def load(cls,path,bridge=None):
        doc=json.loads(Path(path).read_text(encoding='utf-8')); raw=doc['state']
        if doc['sha256']!=digest(raw): raise ValueError('archive checksum mismatch')
        s=decode(raw)
        if s['schema']!=SCHEMA or s['version'] not in ('0.1.0',BATTLE_VERSION): raise ValueError('unsupported save version')
        if bridge is None and s.get('native_archive'):
            bridge=ArchivedRouteBridge(**s['native_archive'])
        obj=cls(s['name'],[],s['seed_value'],s['adaptive'],bridge,s['encounter'])
        for n in s['entity_order']:
            e=Entity.__new__(Entity); e.__dict__.update(s['entities'][n]); obj.entities[n]=e
        for key in ('memory','relationships','combat_tracker','genesis_tracker'):
            getattr(obj,key).__dict__.update(s[key])
        for key in ('step','stability','knowledge','choices','events'): setattr(obj,key,s[key])
        obj.choice_counts=s.get('choice_counts',{})
        if 'choice_counts' not in s:
            for row in obj.choices:
                c=obj.choice_counts.setdefault(row['context'],{}); c[row['chosen']]=c.get(row['chosen'],0)+1
        obj.rng.setstate(s['rng']); return obj
    def check_choices(self):
        # Check archived weighted draws, not full simulation replay.
        for row in self.choices:
            acc=0.0; found=None
            for name,w in zip(row['options'],row['weights']):
                acc+=w
                if w>0 and row['draw']<acc: found=name; break
            if found!=row['chosen'] or found not in row['eligible']: return False
        return True

def atomic_json(path,obj):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.tmp'); tmp.write_text(canonical(obj),encoding='utf-8'); os.replace(tmp,path)

def connect_eie(path, units=1, journal=None):
    # Only trusted explicitly supplied local Python. Snapshot copy is never written back.
    import shutil, tempfile, sys
    path=Path(path).resolve()
    spec=importlib.util.spec_from_file_location('prime_eie_external',path)
    if spec is None or spec.loader is None: raise ValueError('cannot load EIE core')
    module=importlib.util.module_from_spec(spec); sys.modules[spec.name]=module; spec.loader.exec_module(module)
    if 'v0.44.0' not in module.BUILD: raise ValueError('PRIME 02 expects native EIE Research44')
    journal_sha=None
    if journal:
        journal=Path(journal).resolve()
        if not journal.is_file(): raise ValueError('Committed native journal required')
        with tempfile.TemporaryDirectory() as d:
            copy=Path(d)/'snapshot.journal'; shutil.copyfile(journal,copy)
            journal_sha=hashlib.sha256(copy.read_bytes()).hexdigest()
            core=module.EvolutionGenesis.load(str(copy))
    else:
        core=module.EvolutionGenesis()
        if units: core.run(units)
    result=core.verify()
    if not result[0]: raise ValueError('Native verification failed: '+str(result[1]))
    bridge=NativeRouteBridge(core,module.BUILD)
    bridge.metadata={'build':module.BUILD,'wave':core.wave,'proofs':len(core.proofs),
                     'core_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                     'journal_sha256':journal_sha,'source':'journal_copy' if journal else 'independent_Z0_run',
                     'native_verify':True}
    while bridge.cursor<len(core.proofs): bridge.poll(512)
    for record in bridge.records: record['snapshot']=dict(bridge.metadata)
    return bridge

def publish_nexus(sim,bus_path,encounter_id):
    # Use the actual Industries v0.6 bus implementation; standalone needs no dependency.
    from wabbit_common import Bus
    bus=Bus(bus_path); bus.register('prime-battle',BATTLE_VERSION,['battle.snapshot','battle.timeline'])
    # Compact summaries avoid copying whole world snapshots into every bus event.
    rows=[]
    for event in sim.events[-40:]:
        a=event['actor']; t=event.get('target'); before=event['before']; after=event['after']
        row={k:event[k] for k in ('id','step','type','actor','animation')}
        row['target']=t; row['energy_before']={n:before[n]['energy'] for n in (a,t) if n in before}
        row['energy_after']={n:after[n]['energy'] for n in (a,t) if n in after}
        rows.append(row)
    payload={'encounter_id':encounter_id,'summary':sim.summary(),'characters':sim._snapshot(),
             'timeline':rows,'choice_replay':sim.check_choices(),
             'evidence_boundary':'game-side decisions; native witnesses inform exploration only'}
    return bus.publish('prime-battle',BATTLE_VERSION,'battle.snapshot',payload,'game',encounter_id)

def main():
    parser=argparse.ArgumentParser(description='PRIME Battle 02 | standalone / Research44 / Nexus')
    parser.add_argument('--mode',choices=['battle','legacy'],default='battle')
    parser.add_argument('--encounter',choices=['arena','boss','world'],default='arena')
    parser.add_argument('--steps',type=int,default=20); parser.add_argument('--seed',type=int,default=43)
    parser.add_argument('--save',default='prime_battle_02.json'); parser.add_argument('--resume',action='store_true')
    parser.add_argument('--export',default='prime_battle_events_02.json')
    parser.add_argument('--no-learning',action='store_true'); parser.add_argument('--panel',action='store_true')
    parser.add_argument('--eie-core',help='Optional trusted local EIE44_Evolution_Core.py')
    parser.add_argument('--eie-units',type=int,default=1)
    parser.add_argument('--eie-journal',help='Optional committed Stage44 journal; copied read-only')
    parser.add_argument('--bus',help='Optional Industries Nexus SQLite path (requires wabbit_common.py)')
    parser.add_argument('--encounter-id',default='prime-arena')
    args=parser.parse_args()
    if args.eie_journal and not args.eie_core: parser.error('--eie-journal requires --eie-core')
    if args.steps<0 or args.eie_units<0: parser.error('steps and EIE units must be nonnegative')
    if args.mode=='legacy':
        _random_module.seed(args.seed); sim=Universe('Prime-Anime',seed); sim.run(args.steps)
        if args.panel: sim.genesis_control_panel()
        return
    bridge=None
    if args.eie_core:
        bridge=connect_eie(args.eie_core,args.eie_units,args.eie_journal)
        print('Native motion witnesses:',len(bridge.records),'replay errors:',bridge.errors)
    cast= ['PatchworkWabbit','Clockwork Guardian','Guardian Echo'] if args.encounter=='boss' else None
    sim=BattleEngine.load(args.save,bridge) if args.resume else BattleEngine(seeds=cast,seed_value=args.seed,adaptive=not args.no_learning,bridge=bridge,encounter=args.encounter)
    sim.advance(args.steps); sim.save(args.save); atomic_json(args.export,sim.export_events())
    print('\nPRIME BATTLE SUMMARY\n'+json.dumps(sim.summary(),indent=2))
    print('Weighted choice replay:', 'PASS' if sim.check_choices() else 'FAIL')
    if args.bus: print('Nexus event:',publish_nexus(sim,args.bus,args.encounter_id)['id'])
    if args.panel: sim.master_control_panel()

if __name__=='__main__': main()
