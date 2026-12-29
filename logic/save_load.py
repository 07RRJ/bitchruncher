import hashlib
import json
import os
from dataclasses import asdict, dataclass, fields
from time import time
import platformdirs

from core.game_state import (BaseState, EntangledState, GameState, NotResettingState, QuantumState, SuperState, default_game_state)
from utils.constants.file import GAME_NAME, ME

SAVE_VERSION = 2

@dataclass
class LoadResult:
    state: GameState
    status: str
    message: str = ""

def get_save_folder() -> str:
    save_base = platformdirs.user_data_dir(GAME_NAME, ME)
    save_dir = os.path.join(save_base, "save_data")
    os.makedirs(save_dir, exist_ok=True)
    return save_dir

SAVE_FILE = os.path.join(
    get_save_folder(),
    "virus_aka_dont_tuch.json",
)

def generate_hash(data) -> str:
    raw_json = json.dumps(data, sort_keys=True)
    return hashlib.sha256(raw_json.encode()).hexdigest()

def save(state: GameState) -> bool:
    state.save_time = time()
    save_data = asdict(state)

    save_object = {
        "version": SAVE_VERSION,
        "data": save_data,
        "hash": generate_hash(save_data),
    }

    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(save_object, f)
        return True
    except OSError:
        return False

def load() -> LoadResult:
    if not os.path.exists(SAVE_FILE):
        return LoadResult(state=default_game_state(), status="new")

    try:
        with open(SAVE_FILE, "r") as f:
            save_object = json.load(f)
    except (OSError, json.JSONDecodeError):
        return LoadResult(
            state = default_game_state(),
            status = "corrupt",
            message = "The save file could not be read."
        )

    data = save_object.get("data")
    saved_hash = save_object.get("hash")

    if data is None or saved_hash is None:
        return LoadResult(
            state = default_game_state(),
            status = "corrupt",
            message = "The save file is missing required data."
        )

    # if generate_hash(data) != saved_hash:
    #     return LoadResult(
    #         state = default_game_state(),
    #         status = "tampered",
    #         message = "The save file has been tampered with."
    #     )

    state = state_from_dict(data)

    return LoadResult(state=state, status="loaded")

def state_from_dict(data: dict) -> GameState:
    return GameState(
        base = merge_state(BaseState, data.get("base")),
        quantum = merge_state(QuantumState, data.get("quantum")),
        entangled = merge_state(EntangledState, data.get("entangled")),
        super_state = merge_state(SuperState, data.get("super_state")),
        not_reseting = merge_state(
            NotResettingState,
            data.get("not_reseting"),
        ),
        save_time=float(data.get("save_time", time())),
    )


def merge_state(cls, raw_data):
    if not isinstance(raw_data, dict):
        return cls()

    valid_names = {field.name for field in fields(cls)}
    valid_data = {
        key: value
        for key, value in raw_data.items()
        if key in valid_names
    }

    return cls(**valid_data)