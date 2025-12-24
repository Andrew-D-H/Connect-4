import argparse
from agents import RandomAgent, MinimaxAgent, Greedy1PlyAgent
from heuristics import default_heuristic
from game import play_game

AGENTS = {
    "RandomAgent": RandomAgent,
    "MinimaxAgent": MinimaxAgent,
    "Greedy1PlyAgent": Greedy1PlyAgent,
}

def main():
    parser = argparse.ArgumentParser(description="Connect Four CLI")
    parser.add_argument('--mode', choices=['human-ai', 'ai-ai', 'human-human'], default='human-ai')
    parser.add_argument('--seconds', type=float, default=2.0, help="Per-move time limit (seconds).")
    parser.add_argument('--ai1', type=str, default='RandomAgent', help="Agent for Player 1")
    parser.add_argument('--ai2', type=str, default='MinimaxAgent', help="Agent for Player 2")
    parser.add_argument('--first', type=int, choices=[1,2], default=1, help="Who plays first: 1 or 2")
    args = parser.parse_args()

    if args.mode == "ai-ai":
        agent1 = AGENTS.get(args.ai1, RandomAgent)(1, heuristic=default_heuristic)
        agent2 = AGENTS.get(args.ai2, MinimaxAgent)(2, heuristic=default_heuristic)
        play_game(agent1, agent2, start_player=args.first, per_move_seconds=args.seconds, render=True)
    elif args.mode == "human-ai":
        agent2 = AGENTS.get(args.ai2, MinimaxAgent)(2, heuristic=default_heuristic)
        agent1 = None  # Human is player 1
        first = args.first
        if first == 2:
            agent1, agent2 = agent2, None
        play_game(agent1, agent2, start_player=first, per_move_seconds=args.seconds, render=True)
    elif args.mode == "human-human":
        def HumanAgent(player, **kwargs):
            class HA:
                def __init__(self, p): self.player = p
                def get_move(self, board, time_limit, time_remaining):
                    from game import get_human_move
                    return get_human_move(board)
            return HA(player)
        play_game(HumanAgent(1), HumanAgent(2), start_player=args.first, per_move_seconds=args.seconds, render=True)
    else:
        print("Unsupported mode. Choose from: human-ai, ai-ai, or human-human")

if __name__ == "__main__":
    main()