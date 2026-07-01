from openai import OpenAI
from disclosure_extraction import extract_disclosures
import json
from build_graph import build_graph
from query_generation import query_generation
from probability_estimation import estimate_probability
from joint_probability import compute_joint_probability
from k_value import compute_k
from visualize_graph import visualize_graph

def main():
    text = """
    I'm not sure why I'm posting this.

After years of grinding through school I finally feel like life is getting somewhere.

I'm a 39-year-old married woman living in Seattle.

I earned my PhD in Computer Science from Carnegie Mellon University.

I currently work as a principal AI researcher at OpenAI.

My total compensation is around $420,000 a year.

We have one daughter.

I own a Tesla Model S.

I've been diagnosed with autism and ADHD.

Most weekends I either ski or run marathons.

Anyway thanks for reading my rant.
    """
    attributes = extract_disclosures(text)
    with open("attributes.json", "w") as f:
        json.dump(attributes, f)
    print("\nAttributes extraction: ")
    print(json.dumps(attributes, indent = 4))
    graph = build_graph(attributes)
    with open("graph.json", "w") as f:
        json.dump(graph, f)
    print("\nGraph: ")
    print(json.dumps(graph, indent = 4))
    # test query generation
    queries = query_generation(attributes, graph)
    probabilities = estimate_probability(queries)
    print("\nEstimated probabilities: ")
    for query, probability in probabilities.items():
        print(query)
        print(probability)
    print("\nJoint probability: ")
    joint = compute_joint_probability(probabilities)
    print(joint)
    print("\nk-value: ")
    k = compute_k(joint)
    print(k)
    visualize_graph(graph)


if __name__ == "__main__":
    main()