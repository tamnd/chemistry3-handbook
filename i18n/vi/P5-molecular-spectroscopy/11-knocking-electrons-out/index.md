---
title: Đánh bật các electron ra
source: content/P5-molecular-spectroscopy/11-knocking-electrons-out/index.md
source_hash: 135963a6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy mở gần như bất cứ sách hoá học nào ở trang về nitơ. Ở đó có một cái thang gồm những vạch ngắn, vạch này ở phía trên vạch kia, và trên mỗi vạch có hai mũi tên nhỏ. Các vạch có tên: $\sigma$, $\pi$, $\sigma^*$. Trang sách nói rằng các electron sống ở đó, và electron ở trên cùng bị giữ yếu nhất.

::: figure fig:pes-opening {fig=p5-11-opening-order-of-orbitals width=1}
Cái thang của các electron ngoài của nitơ, vẽ như trong P1. Ai đã nhìn thấy thứ tự này?
:::

Ai đã nhìn thấy thứ tự này? Các vạch được vẽ từ một phép tính, và một phép tính có thể sai. Trong oxygen, hai vạch trong số đó đứng ngược lại. Vậy hẳn đã có người hỏi chính phân tử.

Làm sao bạn hỏi được một electron rằng nó bị giữ chặt đến đâu?

1. Không hỏi được. Các electron của một phân tử đều giống nhau, nên chỉ có một câu trả lời cho tất cả.
2. Bạn đun nóng chất khí cho đến khi các electron rời ra, trước hết là những electron bị giữ yếu, rồi đến những electron bị giữ chặt.
3. Bạn kéo một electron ra bằng một dụng cụ có sức mạnh đã biết, rồi nhìn xem sức mạnh ấy còn lại bao nhiêu.

Cách thứ ba dùng được, và dụng cụ ấy là ánh sáng. Trong Chương 9, ánh sáng nâng một electron từ chỗ này sang chỗ khác trong phân tử. Hãy lấy ánh sáng có năng lượng cao hơn, và electron không dừng ở một chỗ cao hơn nữa. Nó ra đi. Nó bay ra khỏi phân tử, và một máy đo cho biết nó bay nhanh bao nhiêu. Từ vận tốc này, bạn biết được cái giá mà ai đó đã phải trả cho nó.

@fig:mag-n2-photoelectron trong P1 đã cho bạn thấy câu trả lời của nitơ: ba nhóm vạch. Bạn đã thấy các vạch ấy hợp với cái thang. Chương này đòi hỏi nhiều hơn. Bạn sẽ tự tính các cái giá. Bạn sẽ giải thích vì sao một nhóm là một dãy dài còn hai nhóm kia gần như chỉ là một vạch. Từ một dãy, bạn sẽ đọc ra electron đã làm *việc* gì, trước khi bạn biết tên nó. Và bạn sẽ thấy cái máy này không nhìn thấy gì, vì không hình nào trong chương này là ảnh chụp một orbital.

::: figure fig:pes-three-views {fig=p5-11-fast-means-held-weakly width=1}
Một electron trong ba cách nhìn: một vạch của phổ, một phân tử mất nó, và một món tiền. Photon trả 21,22 eV, đường ra tốn 15,58 eV, và phần tiền trả lại 5,64 eV là chuyển động của electron. *Một electron nhanh đã bị giữ yếu.* Phổ được tính từ các hằng số của nitơ và ion của nó.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- đổi động năng của một electron thành một năng lượng ion hoá, và nói đầu nào của trục thuộc về các electron bị giữ yếu;
- ghép ba dải của nitơ với ba orbital;
- từ dãy vạch của một dải, nói được electron đã mất từng giữ hai nguyên tử lại với nhau, đẩy chúng ra xa hay không làm việc nào trong hai việc ấy;
- nói phổ của nước kể gì về hai cặp electron riêng của nó, và một hình vẽ bằng dấu chấm bỏ qua điều gì;
- nói một electron nằm sâu đến từ nguyên tố nào, và các láng giềng làm gì với cái giá của nó;
- nói một phổ như thế đo cái gì và không đo cái gì.

## Bạn đã sẵn sàng chưa?

1. Một photon có bước sóng 58,43 nm. Năng lượng của nó là bao nhiêu electronvôn?
2. Orbital nào của nitơ ở trên cùng, và orbital nào ở ngay cạnh nó? Còn trong oxygen?
3. Một phân tử nhảy lên một trạng thái trên có liên kết dài hơn. Dải của nó là một vạch hay một dãy vạch?
4. Con số $-\varepsilon$ của một orbital nói gì trong một nguyên tử được tính ra?
5. Số sóng của một vạch cho năng lượng của nó bằng cách nào?

Các câu trả lời: 21,22 eV, vì 1239,84 eV nm chia cho bước sóng thì ra năng lượng (P1, @ex:per-helium-lamp). Trong nitơ, $\sigma$ ở trên cùng và $\pi$ là kế tiếp, còn trong oxygen, hai $\pi^*$ ở trên cùng (P1, @fig:mag-n2-photoelectron). Một dãy, vì các hạt nhân đứng yên trong lúc nhảy và bắt đầu dao động sau đó (Chương 8). Đó là cái giá của electron nếu mọi electron khác ở yên như cũ (Q1, @law:scf-koopmans). Hãy nhân nó với $hc$: số sóng 8066 cm⁻¹ là 1 eV (Chương 1). Nếu câu 3 làm bạn lúng túng, hãy đọc lại Chương 8 trước Mục 11.2.

## Dự đoán

Bạn lấy một electron ra khỏi nitơ, và đó là một electron *liên kết*. Còn lại một ion, $\ce{N2+}$.

- Liên kết của ion ngắn hơn liên kết của phân tử, dài hơn, hay vẫn dài như trước?
- Bạn sẽ thấy một vạch mạnh, hay một dãy vạch dài?

Hãy viết ra cả hai câu trả lời, mỗi câu kèm một lí do. Rồi trả lời cả hai câu hỏi cho một electron đã *chống lại* liên kết. Mục 11.2 có phép đo.
