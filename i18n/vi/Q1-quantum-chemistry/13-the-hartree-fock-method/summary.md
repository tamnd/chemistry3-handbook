---
title: Tóm tắt
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/summary.md
source_hash: 16c310f8
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy tính bắt đầu bằng một bước chắc chắn là sai. Nó đặt các electron ở đâu đó, tính lực đẩy của chúng, tìm các orbital trong lực đẩy ấy, rồi đi vòng cho đến khi không còn gì thay đổi (@fig:scf-summary).

::: figure fig:scf-summary {fig=q1-13-summary-method width=1}
Phương pháp trên một trang: vòng tròn, tấm thẻ nuôi nó, kết quả, và phần mà nó không bao giờ tìm ra.
:::

- *Quyết định.* Mỗi electron chuyển động trong đám mây trung bình của tất cả các electron khác. Các orbital tạo ra lực đẩy, và lực đẩy tạo ra các orbital (@def:scf-self-consistent).
- *Vòng tròn.* Đoán, dựng, giải, so (@alg:scf-round-trip). Năng lượng dừng lại trước đám mây. Nếu cuộc đi đung đưa, hãy chỉ lấy một phần của mỗi đám mây mới.
- *Năng lượng.* Một $h$ cho mỗi electron, một $J$ cho mỗi cặp, và một $-K$ cho mỗi cặp cùng spin (@law:scf-energy).
- *Phương trình.* $\mathsf{FC} = \mathsf{SCE}$, trong đó $\mathsf F$ được làm ra từ các orbital (@law:scf-fock, @law:scf-roothaan).
- *Các mức.* $-\varepsilon$ là cái giá của một electron nếu các electron khác giữ nguyên như cũ (@law:scf-koopmans). Hai sai số gần như triệt tiêu nhau. Các mức cộng lại không ra năng lượng, vì mỗi lực đẩy có mặt trong hai mức (@law:scf-not-a-sum).
- *Các hàm.* Tích của hai hình chuông là một hình chuông. Vì vậy tích phân nào cũng có công thức, với một hàm tra từ bảng.
- *Kết quả.* Với một tấm thẻ mười con số và một cây bút chì: −2,8605 $E_\mathrm{h}$ cho $\ce{HeH+}$ và −1,1167 $E_\mathrm{h}$ cho $\ce{H2}$.
- *Giới hạn.* Hình dạng phân tử tốt, liên kết hơi quá ngắn, năng lượng liên kết quá nhỏ. Thêm hàm thì đến một giới hạn nằm cao hơn năng lượng thật.

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $E = 2\sum_a h_a + \sum_{ab}(2J_{ab} - K_{ab})$ | @eq:scf-energy | một định thức, mọi electron ở trong các cặp đầy |
| $\mathsf{FC} = \mathsf{SCE}$ | @eq:scf-roothaan | các orbital tốt nhất từ một bộ hàm cố định |
| $E = \sum_a(\varepsilon_a + h_a)$ | @eq:scf-half-sum | các cặp đầy, và chỉ khi vòng tròn đã dừng lại |
| $S = \mathrm{e}^{-\mu R^2}$ | @eq:scf-overlap | hai hình chuông đã chuẩn hoá, cùng số mũ |
| $T = \mu(3 - 2\mu R^2)S$ | @eq:scf-kinetic | như trên |
| $V = -2Z\sqrt{p/\pi}\,S\,F_0(pd^2)$ | @eq:scf-pull | như trên; $d$ từ hạt nhân đến tâm của tích |
| $(ab\vert cd) = 2\sqrt{q/\pi}\,S_{ab}S_{cd}\,F_0(qd^2)$ | @eq:scf-push | như trên, trong mỗi cặp; $d$ giữa hai tích |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $h_a$ | năng lượng của một electron trong $a$: chuyển động và lực hút của các hạt nhân, $E_\mathrm{h}$ | @sec:scf-three-kinds |
| $J_{ab}$, $K_{ab}$ | lực đẩy của hai đám mây; phần bớt đi nhờ cùng spin, $E_\mathrm{h}$ | @sec:scf-three-kinds |
| $\varepsilon_a$ | mức: năng lượng của một electron trong $a$ khi chịu toàn bộ lực đẩy, $E_\mathrm{h}$ | @sec:scf-price |
| $P_{\lambda\sigma}$ | phần tử của ma trận mật độ, không có đơn vị | @def:scf-density-matrix |
| $F_{\mu\nu}$ | phần tử của ma trận Fock, $E_\mathrm{h}$ | @law:scf-fock |
| $(\mu\nu\vert\lambda\sigma)$ | lực đẩy giữa hai đám mây $\phi_\mu\phi_\nu$ và $\phi_\lambda\phi_\sigma$, $E_\mathrm{h}$ | @law:scf-fock |
| $g$, $p$, $\mu$, $q$ | số mũ của một hình chuông; của một tích; phần mà khoảng cách lấy đi; phần chung của hai tích, 1/bohr² | @sec:scf-two-bells |
| $F_0(t)$ | diện tích dưới $\mathrm{e}^{-tu^2}$ từ 0 đến 1, không có đơn vị | @eq:scf-f0 |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau hôm nay một ngày. Nếu có câu nào bạn không nhớ ra, hãy trở lại mục ghi trong ngoặc.

1. Tự hợp là gì, và vì sao nó không có nghĩa là "đúng"? (@sec:scf-round-trip)
2. Beryllium có bao nhiêu $J$ và bao nhiêu $K$? (@sec:scf-three-kinds)
3. Helium có hai electron ở −0,918 $E_\mathrm{h}$. Vì sao năng lượng của nó không phải là −1,836? (@sec:scf-levels-do-not-add-up)
4. Tích của một hình chuông hẹp và một hình chuông rộng nằm ở đâu? (@sec:scf-two-bells)
5. Vì sao một phân tử có hai hàm thì có sáu lực đẩy chứ không phải mười sáu? (@sec:scf-six-numbers)
6. Một đồng nghiệp muốn có năng lượng liên kết tốt hơn và mua thêm hàm. Bạn nói gì với người ấy? (@sec:scf-never)
