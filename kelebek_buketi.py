from pathlib import Path

OUT_FILE = Path("buket.txt")

SCENE = r"""
                     .::.                   .::.
                    .'    '.               .'    '.
                   /   ()   \             /   ()   \
                  |  .----.  |           |  .----.  |
                   \  '--'  /  .-.   .-.  \  '--'  /
                    '.    .'  (   )-(   )  '.    .'
                      '--'     '-'   '-'     '--'
                        \       (o.o)       /
                         \      /   \      /
                          '----'     '----'

                       .---.           .---.
                      /     \         /     \
                     |   *   |  .---. |   *   |
                      \     /  /     \ \     /
                   .---'---'--|  (@)  |--'--'---.
                  /  .---.    \     /    .---.  \
                 |  (  #  )    '---'    (  #  )  |
                  \  '---'    .-. .-.    '---'  /
                   '---.     ( * ) ( * )     .---'
                        |     '-'   '-'     |
                        |  .-------------.  |
                        |  |  zambak &   |  |
                        |  |  kelebek    |  |
                        |  |  buketi     |  |
                        |  '-------------'  |
                         \                 /
                          \               /
                           \             /
                            \           /
                             \         /
                              \       /
                               \     /
                                \   /
                                 \ /
                                  V
                              .=-----=.
                             (  kurdele )
                              '=-----='
                                 / \
                                /   \
                               /     \
                              /       \
                             /         \
"""


def main() -> None:
    print(SCENE.strip("\n"))
    OUT_FILE.write_text(SCENE.strip("\n") + "\n", encoding="utf-8")
    print(f"\nKaydedildi: {OUT_FILE}")


if __name__ == "__main__":
    main()
