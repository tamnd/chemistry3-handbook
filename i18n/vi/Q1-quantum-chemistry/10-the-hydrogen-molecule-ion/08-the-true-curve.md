---
title: Đường cong đúng
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/08-the-true-curve.md
source_hash: 1ed28c34
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần cái bảng, một máy tính bỏ túi và giấy kẻ ô. Các năng lượng đến từ phép tính của chính chúng tôi với phương trình chính xác, và một chương trình đã so điểm thấp nhất và ba ion với các giá trị trong tài liệu. Chưa có người nào làm bài thực hành này.

## Câu hỏi

Một cái bảng có mười một năng lượng và không có gì về chuyển động của electron. Dù vậy, bạn có tìm được động năng ở trong đó không?

::: lab lab:ion-the-true-curve (Một đường cong biết những gì) {kind=data data=h2plus-exact}

**Bảng số liệu.** Khoảng cách tính bằng bohr và năng lượng tính bằng hartree. Nguyên tử tự do với một proton ở xa có −0,5.

| $R$ | Chính xác, trạng thái dưới | Chính xác, trạng thái trên | Hai hàm giữ nguyên, tổng |
| --: | --: | --: | --: |
| 1,00 | −0,45179 | 0,43519 | −0,28837 |
| 1,25 | −0,54180 | 0,20543 | −0,42296 |
| 1,50 | −0,58232 | 0,04350 | −0,49501 |
| 1,75 | −0,59872 | −0,07645 | −0,53382 |
| 2,00 | −0,60263 | −0,16753 | −0,55377 |
| 2,25 | −0,59995 | −0,23764 | −0,56262 |
| 2,50 | −0,59382 | −0,29207 | −0,56483 |
| 3,00 | −0,57756 | −0,36809 | −0,55908 |
| 4,00 | −0,54608 | −0,44555 | −0,53687 |
| 5,00 | −0,52442 | −0,47729 | −0,51920 |
| 6,00 | −0,51197 | −0,49064 | −0,50907 |

**Việc của bạn.**

1. **Vẽ.** Đưa ba cột lên một tờ giấy, khoảng cách sang phải và năng lượng lên trên. Nối các điểm bằng những nét trơn.
2. **Độ sâu và độ dài.** Đọc điểm thấp nhất của cả hai đồ thị cho trạng thái dưới. Cho độ dài bằng picômét và độ sâu bằng electronvolt (1 bohr là 52,92 pm, 1 hartree là 27,21 eV).
3. **Ai ở trên ai?** Hãy kiểm tra ở mỗi hàng rằng tổng nằm trên giá trị chính xác. Bạn có biết vì sao nó phải như thế không?
4. **Độ dốc.** Ở 1,25; 1,50; 1,75; 2,00; 2,25; 4,00 và 5,00 bohr, hai hàng kề trong bảng cách đều hai bên. Ở đó, độ dốc là hiệu của hai giá trị kề chia cho khoảng cách giữa chúng. Hãy tính bảy độ dốc của đồ thị chính xác.
5. **Năng lượng ẩn.** Dùng @eq:ion-virial, $E_\mathrm{k} = -E - R\,\mathrm{d}E/\mathrm{d}R$, để tìm động năng ở bảy chỗ này. Vẽ nó thành một đồ thị mới, với một vạch ở 0,5 cho nguyên tử tự do.
6. **Đọc.** Đồ thị của bạn cắt vạch ấy ở đâu? Electron được lợi gì ở 4 bohr, và nó trả giá gì ở 1,5 bohr?
7. **Một cái bẫy.** Các hàm giữ nguyên có điểm thấp nhất ở gần 2,5 bohr, nơi độ dốc bằng 0. Cách làm của bước 5 cho $E_\mathrm{k}$ = 0,565 ở đó. Giá trị đúng cho các hàm này là 0,383. Sai ở đâu?

:::

## So sánh

Hãy làm bảy bước trước. Rồi nhìn @fig:ion-lab-curves.

::: figure fig:ion-lab-curves {fig=q1-10-data-lab-two-curves width=1}
Bên trái: mười một năng lượng chính xác và đường cong của hai hàm giữ nguyên. Bên phải: động năng từ các độ dốc (điểm) và từ chính hàm sóng (đường).
:::

- **Độ sâu và độ dài.** Chính xác: 2,00 bohr tức 105,7 pm, và 0,1026 hartree tức 2,79 eV. Hai hàm giữ nguyên: chừng 2,5 bohr tức 132 pm, và 0,0648 hartree tức 1,76 eV.
- **Ai ở trên ai?** Tổng là một phỏng đoán cho trạng thái thấp nhất, và không phỏng đoán nào nằm dưới năng lượng đúng (Chương 7).
- **Năng lượng ẩn.**

| $R$, bohr | Độ dốc từ bảng | $E_\mathrm{k}$ từ độ dốc | $E_\mathrm{k}$ từ hàm sóng |
| --: | --: | --: | --: |
| 1,25 | −0,2611 | 0,868 | 0,838 |
| 1,50 | −0,1138 | 0,753 | 0,737 |
| 1,75 | −0,0406 | 0,670 | 0,661 |
| 2,00 | −0,0025 | 0,608 | 0,602 |
| 2,25 | 0,0176 | 0,560 | 0,557 |
| 4,00 | 0,0266 | 0,440 | 0,438 |
| 5,00 | 0,0171 | 0,439 | 0,442 |

- **Đọc.** Đường cong cắt vạch ở giữa 2,25 và 4 bohr. (Chỗ chính xác là 2,70 bohr.) Ở 4 bohr, electron có *ít hơn* 0,06 hartree năng lượng chuyển động so với trong nguyên tử. Ở 1,5 bohr, nó có nhiều hơn 0,24.
- **Các độ dốc tốt đến đâu?** Từ 1,5 bohr trở đi, chúng đúng trong vòng hai phần trăm hartree. Ở 1,25 bohr, đường cong cong nhiều đến mức hai điểm kề cho một độ dốc xấu.
- **Cái bẫy.** Định lí virial dành cho một hàm được tự chọn kích thước của mình. Các hàm giữ nguyên thì không được. Một cách làm đúng với đáp án chính xác có thể sai với một phỏng đoán, và không có gì trong con số báo cho bạn biết.

**Bạn đã tìm thấy gì?** Bạn có một đường cong, đường của toàn bộ năng lượng. Các quy luật chuyển động của electron nằm ở bên trong nó, và chỉ cần một độ dốc là lấy chúng ra được. Chúng tôi không biết dụng cụ nào cho thấy động năng của một electron ở giữa hai proton cách nhau 1,5 bohr. Có định luật này thì bạn vẫn biết nó.
