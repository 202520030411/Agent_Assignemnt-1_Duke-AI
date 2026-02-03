"""
Drone Delivery Classical Planner
--------------------------------
Implements STRIPS-style planning using BFS.
"""

from collections import deque


# STRIPS Helper Functions


def is_applicable(state, action):
    """
    Returns True if action's preconditions are satisfied in state.
    """
    pass


def apply_action(state, action):
    """
    Applies a STRIPS action and returns a NEW state.
    """
    pass


def goal_satisfied(state, goal):
    """
    Checks if all goal fluents are true in the state.
    """
    pass

# Planner (BFS)


def forward_search(initial_state, goal_state, actions):
    """
    Breadth-First Search planner.

    Returns:
        plan (list of action names)
        states_explored (int)
    """
    
    frontier = deque()
    frontier.append((initial_state, []))  # (state, plan)

    visited = set()
    states_explored = 0

    while frontier:

        state, plan = frontier.popleft()
        states_explored += 1

        if goal_satisfied(state, goal_state):
            return plan, states_explored

        if state in visited:
            continue

        visited.add(state)

        for action in actions:

            if is_applicable(state, action):

                new_state = apply_action(state, action)

                if new_state not in visited:
                    frontier.append((new_state, plan + [action['name']]))

    return None, states_explored


# Domain Definition

def create_actions():
    """
    Define ALL ground actions here.
    Returns a list of action dictionaries.
    """
    
    actions = []

    # Example structure:
    # actions.append({
    #     'name': 'Fly(A,B)',
    #     'preconditions': frozenset({...}),
    #     'add_list': frozenset({...}),
    #     'delete_list': frozenset({...})
    # })

    pass


def create_initial_state():
    """
    Returns the initial state as a frozenset.
    """
    pass


def create_goal_state():
    """
    Returns the goal state as a frozenset.
    """
    pass

# Main Runner

def main():

    actions = create_actions()
    initial_state = create_initial_state()
    goal_state = create_goal_state()

    plan, explored = forward_search(initial_state, goal_state, actions)

    print("\n===== RESULT =====")

    if plan:
        print("Plan found!\n")

        for step, action in enumerate(plan, 1):
            print(f"{step}. {action}")

        print("\nPlan length:", len(plan))

    else:
        print("No plan found.")

    print("States explored:", explored)


if __name__ == "__main__":
    main()
