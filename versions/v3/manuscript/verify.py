#!/usr/bin/env python3
"""Exact rational identities for a public-flag erasure obstruction."""

from fractions import Fraction
import json


def matrix(rows):
    return tuple(tuple(Fraction(entry) for entry in row) for row in rows)


def identity(dimension):
    return matrix([[int(row == column) for column in range(dimension)]
                   for row in range(dimension)])


def transpose(value):
    return tuple(zip(*value))


def multiply(left, right):
    return tuple(tuple(sum(first * second for first, second in zip(row, column))
                       for column in transpose(right)) for row in left)


def scale(value, factor):
    return tuple(tuple(entry * factor for entry in row) for row in value)


def add(left, right):
    return tuple(tuple(first + second for first, second in zip(row, other))
                 for row, other in zip(left, right))


def subtract(left, right):
    return add(left, scale(right, -1))


def tensor(left, right):
    return tuple(tuple(first * second for first in left_row for second in right_row)
                 for left_row in left for right_row in right)


def trace(value):
    return sum(value[index][index] for index in range(len(value)))


def projector(vector):
    return multiply(vector, transpose(vector))


def flagged(first, second):
    flag_zero = matrix([[1, 0], [0, 0]])
    flag_one = matrix([[0, 0], [0, 1]])
    return scale(add(tensor(first, flag_zero), tensor(second, flag_one)), Fraction(1, 2))


def expectation(vector, observable):
    return multiply(multiply(transpose(vector), observable), vector)[0][0] / 2


def main():
    correct_amplitude = Fraction(4, 5)
    error_amplitude = Fraction(3, 5)
    overlap = Fraction(3, 5)
    separation = Fraction(4, 5)
    cosine = Fraction(9999, 10001)
    sine = Fraction(200, 10001)
    unit_two = identity(2)
    unit_four = identity(4)
    rotation = matrix([[cosine, -sine], [sine, cosine]])
    assert multiply(transpose(rotation), rotation) == unit_two
    first_vector = matrix([[1], [0]])
    second_vector = matrix([[overlap], [separation]])
    rotated_first = multiply(rotation, first_vector)
    rotated_second = multiply(rotation, second_vector)
    assert rotated_first == matrix([[Fraction(9999, 10001)], [Fraction(200, 10001)]])
    assert rotated_second == matrix([[Fraction(29197, 50005)], [Fraction(40596, 50005)]])
    raw_vectors = [first_vector, rotated_first, rotated_second, second_vector]
    raw_states = [projector(vector) for vector in raw_vectors]
    for state in raw_states:
        assert transpose(state) == state
        assert trace(state) == 1
        assert multiply(state, state) == state
    correct_zero = flagged(raw_states[0], raw_states[3])
    correct_one = flagged(raw_states[3], raw_states[0])
    error_zero = flagged(raw_states[1], raw_states[2])
    error_one = flagged(raw_states[2], raw_states[1])
    joint_rotation = tensor(rotation, unit_two)
    assert error_zero == multiply(multiply(joint_rotation, correct_zero), transpose(joint_rotation))
    assert error_one == multiply(multiply(joint_rotation, correct_one), transpose(joint_rotation))
    states = [correct_zero, error_zero, error_one, correct_one]
    for state in states:
        assert trace(state) == 1
        assert transpose(state) == state
        assert multiply(state, state) == scale(state, Fraction(1, 2))
    for first_index, first_state in enumerate(states):
        for second_state in states[first_index + 1:]:
            assert first_state != second_state
    squared_distances = []
    for left, right, half_distance in [
        (correct_zero, correct_one, Fraction(2, 5)),
        (correct_zero, error_zero, Fraction(100, 10001)),
        (correct_one, error_one, Fraction(100, 10001)),
        (error_zero, error_one, Fraction(2, 5)),
    ]:
        difference = subtract(left, right)
        assert multiply(difference, difference) == scale(unit_four, half_distance ** 2)
        squared_distances.append(str(half_distance ** 2))
    amplitudes = [correct_amplitude, error_amplitude, -error_amplitude, correct_amplitude]
    doubled_norm_vector = tuple(row for amplitude, vector in zip(amplitudes, raw_vectors)
                                for row in scale(vector, amplitude))
    assert multiply(transpose(doubled_norm_vector), doubled_norm_vector)[0][0] == 2
    probabilities = []
    for index, state in enumerate(raw_states):
        block = doubled_norm_vector[2 * index:2 * index + 2]
        probability = multiply(transpose(block), block)[0][0] / 2
        assert probability > 0
        assert scale(projector(block), 1 / (2 * probability)) == state
        probabilities.append(probability)
    assert probabilities == [Fraction(8, 25), Fraction(9, 50), Fraction(9, 50), Fraction(8, 25)]
    assert sum(probabilities) == 1
    bit_error_rate = probabilities[1] + probabilities[2]
    chernoff_coefficient = 2 * trace(multiply(correct_zero, correct_one))
    assert chernoff_coefficient == overlap ** 2
    threshold = bit_error_rate / (1 - bit_error_rate)
    assert chernoff_coefficient == Fraction(9, 25) < threshold == Fraction(9, 16)
    pauli_x = matrix([[0, 1], [1, 0]])
    pauli_z = matrix([[1, 0], [0, -1]])
    basis_rotation = matrix([[correct_amplitude, -error_amplitude],
                             [error_amplitude, correct_amplitude]])
    bob_plus = multiply(multiply(basis_rotation, add(pauli_z, scale(pauli_x, overlap))),
                        transpose(basis_rotation))
    bob_minus = multiply(multiply(basis_rotation, subtract(pauli_z, scale(pauli_x, overlap))),
                         transpose(basis_rotation))
    for observable in [bob_plus, bob_minus]:
        assert observable == transpose(observable)
        assert multiply(observable, observable) == scale(unit_two, 1 + overlap ** 2)
    scaled_bell_operator = tensor(add(tensor(pauli_z, add(bob_plus, bob_minus)),
                                      tensor(pauli_x, subtract(bob_plus, bob_minus))), unit_two)
    scaled_bell_value = expectation(doubled_norm_vector, scaled_bell_operator)
    attenuation = 1 - 4 * bit_error_rate * (1 - bit_error_rate) * (1 - cosine)
    assert scaled_bell_value == 2 * (1 + overlap ** 2) * attenuation
    bell_squared_minus_four = scaled_bell_value ** 2 / (1 + overlap ** 2) - 4
    assert scaled_bell_value > 0
    assert bell_squared_minus_four == Fraction(1404572848708644, 976757822265625) > 0
    obstruction = separation - 2 * sine
    assert obstruction == Fraction(38004, 50005) > 0
    flag_swap = tensor(unit_two, pauli_x)
    assert multiply(multiply(flag_swap, correct_zero), flag_swap) == correct_one
    assert multiply(multiply(flag_swap, error_zero), flag_swap) == error_one
    reflection = matrix([[overlap, separation], [separation, -overlap]])
    difference_axis = matrix([[separation, -overlap], [-overlap, -separation]])
    sign_operator = tensor(difference_axis, pauli_z)
    preserving_unitary = tensor(reflection, pauli_x)
    assert multiply(transpose(preserving_unitary), preserving_unitary) == unit_four
    assert multiply(sign_operator, sign_operator) == unit_four
    assert subtract(correct_zero, correct_one) == scale(sign_operator, separation / 2)
    for state in [correct_zero, correct_one]:
        assert multiply(multiply(preserving_unitary, state), transpose(preserving_unitary)) == state
    error_difference = subtract(error_zero, error_one)
    averaged_difference = scale(add(error_difference, multiply(
        multiply(preserving_unitary, error_difference), transpose(preserving_unitary))), Fraction(1, 2))
    double_angle_cosine = cosine ** 2 - sine ** 2
    sharp_residual = separation * abs(double_angle_cosine)
    assert sharp_residual == Fraction(399760004, 500100005)
    assert averaged_difference == scale(sign_operator, separation * double_angle_cosine / 2)
    assert trace(multiply(sign_operator, error_difference)) / 2 == sharp_residual
    assert multiply(averaged_difference, averaged_difference) == scale(unit_four, (sharp_residual / 2) ** 2)
    support_projection = scale(correct_zero, 2)
    assert multiply(support_projection, support_projection) == support_projection
    assert trace(multiply(support_projection, correct_zero)) == 1
    assert trace(multiply(support_projection, correct_one)) == overlap ** 2
    diagonal_rotation = matrix([[1, -1], [1, 1]])
    quarter_turn_states = [scale(multiply(multiply(diagonal_rotation, state),
                                         transpose(diagonal_rotation)), Fraction(1, 2))
                           for state in [raw_states[0], raw_states[3]]]
    quarter_turn_errors = [flagged(quarter_turn_states[0], quarter_turn_states[1]),
                          flagged(quarter_turn_states[1], quarter_turn_states[0])]
    erased_outputs = [scale(add(state, multiply(multiply(preserving_unitary, state),
                                               transpose(preserving_unitary))), Fraction(1, 2))
                      for state in quarter_turn_errors]
    assert erased_outputs[0] == erased_outputs[1]
    print(json.dumps({
        'status': 'all exact identities satisfied',
        'arithmetic': 'Python fractions.Fraction; rational matrix equalities',
        'state_dimensions': {'E': 2, 'T': 2, 'ET': 4, 'ABE': 8},
        'positive_key_probabilities': list(map(str, probabilities)),
        'four_flagged_states_distinct': True,
        'positive_density_certificates': 'Each state is a half-sum of two orthogonal rank-one projectors.',
        'squared_difference_coefficients': squared_distances,
        'trace_distances': {'correct_pair': str(separation), 'correct_to_error': str(sine)},
        'disturbance_bound': str(obstruction),
        'sharp_residual_under_exact_preservation': str(sharp_residual),
        'attaining_channel': 'Half identity plus half conjugation by W tensor X; both correct states fixed.',
        'theta_pi_over_four_exact_flagged_erasure': True,
        'unflagged_residual_under_exact_preservation': str(separation),
        'chernoff_preserving_measurement_distributions': [['1', '0'], [str(overlap ** 2), str(1 - overlap ** 2)]],
        'Q': str(chernoff_coefficient),
        'QBER': str(bit_error_rate),
        'QBER_over_one_minus_QBER': str(threshold),
        'CHSH_squared_minus_4': str(bell_squared_minus_four),
        'scope': 'Finite witness and attaining-channel identities; arbitrary-channel lower bounds and parameter-family proofs are in note.tex.'
    }, indent=2))


if __name__ == '__main__':
    main()
