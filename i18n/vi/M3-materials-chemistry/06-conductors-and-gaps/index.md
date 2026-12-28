---
title: Chất dẫn điện và vùng cấm
source: content/M3-materials-chemistry/06-conductors-and-gaps/index.md
source_hash: ee671686
translator: agent:vi-2026-12
reviewed_by: ""
---
Hai chiếc đèn nhỏ đứng cạnh nhau trên bàn. Mỗi chiếc là một hạt nhựa trong suốt có hai sợi dây, và cả hai hạt đều không có màu. Một dòng điện nhỏ chạy qua cả hai. Một chiếc sáng đỏ, chiếc kia sáng xanh lam (@fig:jnc-opening). *Nếu không phải nhựa thì cái gì khác nhau ở đây?*

::: figure fig:jnc-opening {fig=m3-06-opening-two-clear-lamps width=1}
Hai điốt có vỏ trong suốt. Các điện áp là những giá trị điển hình mà từ đó những chiếc đèn như thế bắt đầu sáng [@andre2014].
:::

Hãy tăng điện áp từ từ, bắt đầu từ 0. Đèn đỏ bắt đầu sáng ở gần 1,8 vôn, còn đèn xanh lam vẫn tối. Nó cần khoảng 2,5. Vậy màu và điện áp đi cùng nhau. Với một chiếc đèn thì đó là chuyện lạ. Một sợi dây nóng đỏ sẽ vàng lên rồi trắng ra khi bạn cho nó nhiều hơn, và nó chẳng bận tâm bạn đã bắt đầu từ điện áp nào.

Lịch sử cũng có một câu đố. Điốt đỏ đã có trong cửa hàng từ những năm 1960. Một chiếc xanh lam tốt phải đến khoảng ba mươi năm sau mới có, và những người làm ra nó được trao giải Nobel [@nobelphysics2014background]. Vì sao màu xanh lam lại khó đến thế?

Chiếc đèn này là một chi tiết có công việc. Việc của nó là biến electron thành photon của một màu, và phí phạm càng ít càng tốt. Trong chương này bạn đi theo một electron qua chi tiết ấy. Nó ra khỏi một sợi dây, nó vượt một ranh giới bên trong tinh thể, nó rơi xuống, và đôi khi một photon bay đi. Bạn sẽ thấy rằng hầu như mọi chuyện đều xảy ra trong một lớp mỏng hơn sợi tóc rất nhiều. Phần còn lại của tinh thể chỉ để dẫn electron đến đó.

::: figure fig:jnc-three-views {fig=m3-06-three-views-blue-diode width=1}
Một điốt xanh lam với ba cách nhìn. Với mắt, đó là một hạt nhựa có một điểm sáng. Với các nguyên tử, đó là gallium và nitrogen, mỗi nguyên tử có bốn hàng xóm. Trên giấy, đó là hai vùng và một electron rơi qua vùng cấm.
:::

Và đây là ý nghĩ mà chương này lấy đi của bạn: *điốt là một sợi dây phát sáng.* Sợi dây sáng trên suốt chiều dài, vì nó nóng. Điốt sáng ở một chỗ mỏng, và nó không cần phải nóng chút nào.

## Mục tiêu

Sau chương này bạn có thể:

- nói một nguyên tử lạ đem gì đến cho tinh thể, đếm các hạt tải điện, và tính độ dẫn điện;
- vẽ các vùng ở một ranh giới trong tinh thể, khi không có và khi có điện áp, và nói dòng điện đi theo chiều nào;
- tìm vùng cấm từ một màu và từ một điện áp, và giải thích vì sao con số thứ hai thấp hơn một chút;
- ước lượng vùng cấm của một tinh thể trộn, và nói ước lượng ấy chắc đến đâu;
- đếm electron và photon, và tính xem phần nào của năng lượng thành ánh sáng.

## Bạn đã sẵn sàng chưa?

1. Một chất rắn có vùng cấm 1,12 eV. Trong nó, một photon 1,0 eV làm gì, và một photon 1,5 eV làm gì?
2. Lỗ trống là gì, và nó đi về phía nào khi các electron đi sang trái?
3. Một photon có bước sóng 496 nm. Năng lượng của nó là bao nhiêu eV?
4. $\mathrm{e}^{0{,}10/0{,}0259}$ bằng bao nhiêu?

Đây là câu trả lời. Ở câu 1, photon 1,0 eV đi qua. Photon 1,5 eV bị giữ lại, và nó nâng một electron qua vùng cấm (@sec:mse-edge). Ở câu 2, đó là một chỗ trống trong một vùng gần như đầy. Nó đi sang phải, vì mỗi electron dọn sang bên thì để lại chỗ cũ trống (@def:mse-electron-hole). Ở câu 3, đó là $1240/496 = 2{,}50$ eV. Ở câu 4, số mũ là 3,86, và kết quả vào khoảng 47.

::: informal (Những gì cần mang theo từ các chất rắn trước đây)
Electron của một tinh thể có chỗ của mình trong các vùng. Trong chất bán dẫn, một vùng thì đầy, vùng tiếp theo thì trống, và giữa hai vùng là vùng cấm $E_\mathrm{g}$. Một electron ở vùng trên và một lỗ trống ở vùng dưới là hai loại *hạt tải điện*. Nhiệt lay với độ lớn khoảng $k_\mathrm{B}T$, tức là 0,0259 eV ở 300 K. Một nguyên tử lạ có thể đem đến một hạt tải điện mà không cần cú lay nào lớn (@sec:mse-one-more).
:::

## Dự đoán

Một điốt xanh lam cho photon 2,65 eV. Bạn tăng điện áp từ từ và nhìn trong bóng tối. Một electron đi qua điện áp 1 V thì nhận 1 eV. Ánh sáng đầu tiên đến lúc nào: đúng ở 2,65 V, thấp hơn một chút, hay thấp hơn nhiều?

Hãy chọn một và viết ra, cùng với lí do của bạn. Câu trả lời đến ở @sec:jnc-missing.
