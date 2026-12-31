import random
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

        return random.choices(
            candidates,
            weights=weights,
            k=1
        )[0]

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

        return random.choices(
            list(weights.keys()),
            weights=list(weights.values()),
            k=1
        )[0]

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

        chosen = random.choices(
            allies,
            weights=weights,
            k=1
        )[0]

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

        while name in self.entities:

            name = (
                a.name[:2]
                + b.name[-2:]
                + random.choice(string.ascii_lowercase)
            )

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

sim = Universe(
    "Prime-Anime",
    seed
)

sim.run(
    steps=200
)

sim.genesis_control_panel()
