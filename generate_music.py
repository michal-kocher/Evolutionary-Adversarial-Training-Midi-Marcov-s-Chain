"""
Skrypt do generowania muzyki z zapisanej macierzy Markova.

Użycie:
    python generate_music.py
    
Wygeneruje nowy plik MIDI używając wytrenowanej macierzy Markova.
"""

import numpy as np
import pretty_midi
from Markov_Poc import load_and_generate_music


def main():
    print("=" * 60)
    print("Generator muzyki w stylu Chopina")
    print("=" * 60)
    
    # Parametry
    matrix_path = "best_markov_matrix.npy"
    output_midi = "nowa_muzyka_chopin.mid"
    n_sequences = 20  # Liczba sekwencji
    tempo = 120  # BPM
    
    try:
        # Wczytaj macierz i generuj muzykę
        sequences = load_and_generate_music(
            matrix_path=matrix_path,
            output_midi_path=output_midi,
            n_sequences=n_sequences,
            tempo=tempo
        )
        
        print(f"\n✅ Sukces!")
        print(f"   Wygenerowano {len(sequences)} sekwencji")
        print(f"   Zapisano do: {output_midi}")
        print(f"   Tempo: {tempo} BPM")
        
        # Wyświetl przykładową sekwencję
        print(f"\n🎵 Przykładowa sekwencja:")
        print(f"   {sequences[0]}")
        
    except FileNotFoundError:
        print(f"\n❌ BŁĄD: Nie znaleziono pliku {matrix_path}")
        print("   Najpierw uruchom Markov_Poc.py aby wytrenować model!")
    except Exception as e:
        print(f"\n❌ BŁĄD: {e}")


if __name__ == "__main__":
    main()

