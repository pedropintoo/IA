def normalize_edges(edges):
    """Normalize edges so that ('a', 'b') is the same as ('b', 'a')."""
    return {tuple(sorted(edge)) for edge in edges}

def compare_test_independence_results(expected_results, obtained_results):
    all_match = True

    for test_name, (expected_edges, expected_independence) in expected_results.items():
        # Obter resultados correspondentes
        obtained_edges, obtained_independence = obtained_results[test_name]

        # Normalizar as arestas
        expected_edges_set = normalize_edges(expected_edges)
        obtained_edges_set = normalize_edges(obtained_edges)

        # Comparar as arestas (edges)
        edges_match = expected_edges_set == obtained_edges_set
        if not edges_match:
            print(f"Test {test_name}: Edges do not match!")
            print("Expected Edges:", expected_edges)
            print("Obtained Edges:", obtained_edges)
        else:
            print(f"Test {test_name}: Edges match.")

        # Comparar independência
        independence_match = expected_independence == obtained_independence
        if not independence_match:
            print(f"Test {test_name}: Independence result does not match!")
            print("Expected Independence:", expected_independence)
            print("Obtained Independence:", obtained_independence)
        else:
            print(f"Test {test_name}: Independence result matches.")

        # Atualizar o status geral
        all_match = all_match and edges_match and independence_match

    print("\nOverall Match:", all_match)
    return all_match

# Resultados esperados
expected_results = {
    "s_t, c_c, [d, m_f, b_v, s_m]": ([('c_c', 's_s'), ('c_s', 'a'), ('b_a', 'c_s')], True),
    "s_t, c_c, [d]": ([('c_c', 's_s'), ('s_s', 's_m'), ('s_s', 'm_f'), ('s_s', 'b_v'), ('b_v', 'c_s'), ('b_v', 'b_a'), ('c_s', 'a'), ('m_f', 's_m'), ('b_v', 'm_f'), ('b_a', 'c_s'), ('b_v', 's_m')], True),
    "s_t, s_q, [d]": ([('s_q', 's_p'), ('s_q', 'v_p'), ('v_p', 'm_f'), ('v_p', 'b_v'), ('b_v', 'c_s'), ('b_v', 'b_a'), ('c_s', 'a'), ('b_a', 'c_s'), ('b_v', 'm_f'), ('s_p', 'v_p')], True),
    "d, b_v, [car_s]": ([('b_v', 'c_s'), ('b_v', 'b_a'), ('c_s', 'a'), ('c_c', 's_s'), ('s_t', 'd'), ('s_q', 's_p'), ('s_q', 'v_p'), ('s_s', 's_m'), ('s_s', 'm_f'), ('s_s', 'b_v'), ('v_p', 'm_f'), ('v_p', 'd'), ('v_p', 'b_v'), ('b_a', 'c_s'), ('c_c', 'f_s'), ('c_c', 's_q'), ('b_v', 'm_f'), ('s_q', 's_t'), ('c_c', 's_t'), ('f_s', 's_q'), ('m_f', 's_m'), ('f_s', 's_t'), ('d', 'm_f'), ('b_v', 'd'), ('s_p', 'v_p'), ('b_v', 's_m')], False),
    "d, b_v, [a]": ([('b_v', 'c_s'), ('b_v', 'b_a'), ('b_a', 'c_s')], True)
}

# Resultados obtidos (substituir pelos valores reais obtidos)
obtained_results = {
    "s_t, c_c, [d, m_f, b_v, s_m]": ([('c_c', 's_s'), ('c_s', 'a'), ('c_s', 'b_a')], True),
    "s_t, c_c, [d]": ([('s_m', 'b_v'), ('m_f', 'b_v'), ('c_s', 'b_a'), ('s_s', 's_m'), ('s_s', 'b_v'), ('s_m', 'm_f'), ('c_c', 's_s'), ('s_s', 'm_f'), ('b_v', 'b_a'), ('c_s', 'a'), ('b_v', 'c_s')], True),
    "s_t, s_q, [d]": ([('m_f', 'b_v'), ('c_s', 'b_a'), ('s_q', 's_p'), ('b_v', 'b_a'), ('v_p', 'b_v'), ('c_s', 'a'), ('s_p', 'v_p'), ('b_v', 'c_s'), ('s_q', 'v_p'), ('v_p', 'm_f')], True),
    "d, b_v, [car_s]": ([('s_m', 'b_v'), ('v_p', 'd'), ('m_f', 'b_v'), ('s_t', 'd'), ('s_m', 'm_f'), ('s_q', 's_p'), ('c_c', 's_s'), ('b_v', 'b_a'), ('s_t', 'f_s'), ('s_q', 'v_p'), ('s_s', 's_m'), ('s_q', 'f_s'), ('s_t', 's_q'), ('m_f', 'd'), ('d', 'b_v'), ('c_s', 'b_a'), ('s_s', 'b_v'), ('s_s', 'm_f'), ('c_c', 's_t'), ('c_c', 'f_s'), ('v_p', 'b_v'), ('c_s', 'a'), ('s_p', 'v_p'), ('v_p', 'm_f'), ('c_c', 's_q'), ('b_v', 'c_s')], False),
    "d, b_v, [a]": ([('b_v', 'b_a'), ('b_v', 'c_s'), ('c_s', 'b_a')], True)
}

# Comparação
compare_test_independence_results(expected_results, obtained_results)
