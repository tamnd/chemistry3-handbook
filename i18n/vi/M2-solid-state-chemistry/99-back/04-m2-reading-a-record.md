---
title: Cách đọc một tệp
source: content/M2-solid-state-chemistry/99-back/04-m2-reading-a-record.md
source_hash: 96bc88b0
translator: agent:vi-2026-12
reviewed_by: ""
---

Tệp của một tinh thể là một tệp văn bản thường, và trình soạn thảo nào cũng mở được. Trang này đi qua một tệp như thế từ trên xuống dưới. Đó là tệp của rutile mà Chương 4 và Chương 5 dùng: số 9004141 trong Crystallography Open Database [@cod9004141]. Chúng tôi bỏ vài dòng và rút ngắn vài dòng khác. Dấu thập phân trong một tệp như thế luôn là dấu chấm, kể cả trên một máy tính ở Việt Nam vốn viết dấu phẩy.

## Phần đầu: ai, ở đâu, khi nào {#sec:m2-record-head}

| Dòng trong tệp | Nó cho bạn biết gì |
| :------------------------------------ | :---------------------------------------- |
| `#$Revision: 291351 $` | tệp có một lịch sử; nếu một con số thay đổi, bạn tìm ra được là khi nào |
| `data_9004141` | dữ liệu bắt đầu ở đây; một tệp có thể chứa nhiều khối |
| `_publ_author_name` 'Meagher, E. P.', 'Lager, G. A.' | ai đã đo |
| `_journal_name_full` 'The Canadian Mineralogist' | in ở đâu |
| `_journal_volume` 17, `_journal_page_first` 77, `_journal_year` 1979 | bài báo ở đằng sau tệp |
| `_publ_section_title` ... 'Sample at 25 degrees C' | tên bài, và ở đây có cả nhiệt độ |

Hãy đọc tên bài trước. Bài báo này nói về rutile được *đun nóng*, nên cơ sở dữ liệu có nhiều tệp từ nó. Nếu bạn lấy nhầm tệp, mọi khoảng cách của bạn sẽ là của một tinh thể nóng, và trong tệp không có gì cảnh báo bạn lần thứ hai.

Phần đầu cũng nói rằng các con số đến từ một bộ sưu tập khác, và bạn được dùng chúng nếu nêu tên bài báo. Nêu tên bài báo là cái giá phải trả, và bạn nên luôn luôn trả.

## Cái hộp {#sec:m2-record-box}

| Dòng trong tệp | Nó cho bạn biết gì |
| :------------------------------------ | :---------------------------------------- |
| `_chemical_formula_sum` 'O2 Ti' | công thức, với các chữ theo thứ tự bảng chữ cái |
| `_space_group_IT_number` 136 | số của nhóm không gian trong bộ bảng lớn, từ 1 đến 230 |
| `_symmetry_space_group_name_H-M` 'P 42/m n m' | kí hiệu $P4_2/mnm$, gõ mà không có chữ nhỏ ở chân |
| `_cell_length_a` 4.593, `_cell_length_b` 4.593, `_cell_length_c` 2.959 | các cạnh, tính bằng ångström; nhân 100 thì ra picômét |
| `_cell_angle_alpha` 90, và hai dòng nữa | các góc, tính bằng độ |
| `_cell_formula_units_Z` 2 | hai đơn vị TiO₂ trong hộp |
| `_cell_volume` 62.422 | thể tích, tính bằng ångström khối |
| `_exptl_crystal_density_diffrn` 4.250 | khối lượng riêng theo g/cm³, *tính ra* từ các dòng ở trên |

Ở phần này, bạn bắt được phần lớn các tệp sai, và chỉ cần ba phép tính nhỏ.

*Thể tích.* $4{,}593^2 \times 2{,}959 = 62{,}42$. Khớp.

*Khối lượng riêng.* Hai đơn vị 79,87 g/mol trong thể tích này cho 4,249 g/cm³. Tệp ghi 4,250. Có lẽ một khối lượng mol cũ hơn đứng sau chữ số cuối. Lệch 0,001 thì không đáng kể. Lệch hai lần thì $Z_\mathrm{f}$ hoặc công thức đã sai.

*Kí hiệu và các cạnh.* Số 4 trong kí hiệu đòi $a = b$ và ba góc vuông (@sec:rpt-seven-systems). Có đủ cả.

Con số trong ngoặc, như trong `5.6401(2)`, là độ không đảm bảo của chữ số cuối. Trong tệp này không có. Vậy từ tệp, bạn không biết 4,593 chính xác đến đâu, và muốn biết thì phải mở bài báo.

## Các phép {#sec:m2-record-moves}

Tiếp theo là mười sáu dòng, mỗi dòng một phép. Đây là ba dòng trong số đó.

| Dòng trong tệp | Nói bằng lời |
| :------------------------ | :---------------------------------------------------- |
| `x,y,z` | đứng yên |
| `x,y,-z` | một tấm gương ở mặt sàn |
| `1/2-y,1/2+x,1/2+z` | quay một phần tư vòng, và lên nửa cạnh: trục xoắn $4_2$ |

Hãy lấy dòng thứ ba và đặt vào đó vị trí (0, 0, 0) của titanium (titan) thứ nhất. Kết quả là $(\tfrac12, \tfrac12, \tfrac12)$, titanium ở chính giữa. Cả mười sáu dòng đều cho một trong hai vị trí này. Vậy titanium có mặt hai lần.

## Các nguyên tử {#sec:m2-record-atoms}

| Tên | x | y | z | `_atom_site_U_iso_or_equiv` |
| :--- | --: | --: | --: | --: |
| Ti | 0,00000 | 0,00000 | 0,00000 | 0,00532 |
| O | 0,30510 | 0,30510 | 0,00000 | 0,00760 |

Hai dòng, và đó là cả tinh thể. Các vị trí là phần của các cạnh (@def:cub-fractional). Mười sáu phép làm ra bốn oxygen (oxi) từ một oxygen: $(x, x, 0)$, $(-x, -x, 0)$, $(\tfrac12+x, \tfrac12-x, \tfrac12)$ và $(\tfrac12-x, \tfrac12+x, \tfrac12)$. Hai titanium và bốn oxygen là hai đơn vị TiO₂, đúng như cái hộp nói. Đây là phép kiểm tra tốt nhất, vì nó dùng cùng lúc các phép, các vị trí và công thức.

Con số cuối cho biết nguyên tử dao động hay bị nhoè đi bao nhiêu, tính bằng ångström vuông. Căn bậc hai của 0,0053 là 0,073, nên dọc theo một phương bất kì, titanium lệch khỏi chỗ của nó khoảng 7 pm. Một giá trị lớn gấp mười, hoặc một giá trị âm, là dấu hiệu có ai đó đã đặt nhầm nguyên tử vào đó.

Vài tệp có thêm một cột nữa, `_atom_site_occupancy`. Nó là 1 khi chỗ ấy đầy. Nếu nó là 0,5 thì chỉ một nửa số ô mạng có nguyên tử ở đó. Với wüstite và với các tinh thể hỗn hợp, đây là cột quan trọng nhất (@lab:fex-weigh-the-model).

## Bạn lấy được gì từ tệp {#sec:m2-record-out}

*Oxygen cách titanium ở đỉnh bao xa? Còn cách titanium ở chính giữa bao xa?*

Đến đỉnh: $0{,}3051 \times \sqrt 2 \times 459{,}3 = 198{,}2$ pm. Có hai oxygen như thế.

Đến chính giữa: oxygen ở $(x, x, 0)$ cách $(0{,}5 - 0{,}3051) \times \sqrt 2 \times 459{,}3 = 126{,}6$ pm trên mặt sàn, và cách nửa cạnh $c$, 147,95 pm, theo chiều cao. Vậy khoảng cách là $\sqrt{126{,}6^2 + 147{,}95^2} = 194{,}7$ pm. Có bốn oxygen như thế.

Vậy hình bát diện của rutile hơi dài theo một hướng. Bạn đã tìm ra điều ấy vào một buổi tối bên bàn bếp, với một tệp văn bản và phím căn bậc hai.

## Bảy câu hỏi cho bất cứ tệp nào {#sec:m2-record-questions}

1. Đây có đúng là chất, là *dạng* và là nhiệt độ mà bạn muốn không?
2. Tệp đến từ một phép đo, hay có người đã tính ra cấu trúc? Tệp tốt nói rõ điều này.
3. Thể tích và khối lượng riêng có khớp không?
4. Các phép và các vị trí có cho đúng công thức không?
5. Khoảng cách ngắn nhất có thể có thật không? Hai nguyên tử cách nhau 90 pm là một lỗi, nếu không nguyên tử nào là hydrogen (hiđro).
6. Có chỗ nào được chiếm dưới 1 không, và bài báo có nói vì sao không?
7. Bài báo nói điều gì mà tệp bỏ qua?

Một tệp trượt một trong các câu này vẫn có thể có ích. Nhưng khi đó bạn biết không được tin những con số nào của nó.
