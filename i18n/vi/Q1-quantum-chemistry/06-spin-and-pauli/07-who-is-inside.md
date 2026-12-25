---
title: "Bài thực hành với số liệu: ai ở bên trong?"
source: content/Q1-quantum-chemistry/06-spin-and-pauli/07-who-is-inside.md
source_hash: 92c79d0b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần chín con số đo được và một máy tính cầm tay. Các con số lấy từ cơ sở dữ liệu của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ (NIST), và một chương trình đã chép chúng. Chưa có người nào so chúng với trang gốc.

## Câu hỏi

Bạn không thể nhìn vào một nguyên tử để đếm các electron ở gần hạt nhân. Nhưng bạn có thể kéo chúng ra lần lượt từng electron một và ghi lại từng cái giá. Từ các giá ấy, bạn có nói được bao nhiêu electron đã ở bên trong không?

::: lab lab:spi-who-is-inside (Chín cái giá) {kind=data data=ionization-energies}

Mọi việc ở đây đều làm với các con số.

Các năng lượng, tính bằng eV, để lần lượt lấy từng electron đi [@kramida2024]:

| Nguyên tố | Thứ nhất | Thứ hai | Thứ ba | Thứ tư |
| --- | ---: | ---: | ---: | ---: |
| He | 24,587 | 54,418 | | |
| Li | 5,392 | 75,640 | 122,454 | |
| Be | 9,323 | 18,211 | 153,896 | 217,719 |

**Việc của bạn.**

1. **Các tổng.** Cộng các giá của mỗi nguyên tố lại. Thêm một dấu trừ, tổng ấy là năng lượng của cả nguyên tử.
2. **Tất cả ở bên trong.** Tính năng lượng của mỗi nguyên tử với *tất cả* electron trong 1s, theo @eq:spi-all-in-1s. So với các tổng của bạn, tính bằng phần trăm.
3. **Hai electron ở bên trong.** Bây giờ giả sử chỉ có hai electron trong 1s. Tính năng lượng của hai electron ấy, cho Li⁺ và Be²⁺, với $N = 2$. So nó với tổng của *hai giá cuối* ở mỗi nguyên tố.
4. **Bước nhảy.** Với mỗi nguyên tố, chia mỗi giá cho giá đứng ngay trước nó. Bước nhảy lớn nhất ở đâu?
5. **Electron ngoài.** Hai electron trong lẽ ra che mất hai điện tích của hạt nhân lithium. Vậy electron thứ ba lẽ ra cảm thấy điện tích 1, và ở mức $n = 2$ nó lẽ ra có giá $13{,}606/4$ eV. Hãy so số này với giá đo được. Chỗ khác nhau nói lên điều gì?

Vẽ các thanh của bạn từ bước 1 và bước 2 vào @fig:spi-data-lab-bars.

:::

::: figure fig:spi-data-lab-bars {fig=q1-06-data-lab-bars width=0.95}
Tổng của các giá đo được. Bên cạnh mỗi thanh có chỗ cho thanh của chính bạn, với tất cả electron trong 1s.
:::

## So sánh

Hãy tự làm trước. Đây là các con số của chúng tôi.

- **Các tổng.** 79,005; 203,486 và 399,149 eV.
- **Tất cả ở bên trong.** 77,5; 230,2 và 510,4 eV. Helium thấp hơn số đo 2 %, lithium cao hơn 13 % và beryllium cao hơn 28 %.
- **Hai electron ở bên trong.** Li⁺: 196,5 eV so với 198,1 đo được. Be²⁺: 370,0 so với 371,6. Cả hai lệch chưa đến 1 %, và cả hai đều hơi *thấp*, như helium.
- **Bước nhảy.** Lithium: gấp 14 lần giữa giá thứ nhất và giá thứ hai. Beryllium: 2,0, rồi 8,5, rồi 1,4. Lần nào bước nhảy lớn cũng đến khi chỉ còn lại hai electron.
- **Electron ngoài.** 3,40 eV so với 5,39 đo được. Nó đắt hơn, vậy nó cảm thấy nhiều hơn một điện tích. Đám mây của nó vào đến giữa hai electron trong, và ở đó chúng che hạt nhân ít hơn.

**Số liệu nói gì.** Công thức với một orbital khớp ở mọi nơi còn lại hai electron, trong ba nguyên tố khác nhau, và hỏng ngay khi có nhiều hơn. Con số hai đi ra từ các giá. Ta không hề đưa nó vào.

**Số liệu không nói gì.** Chín con số này không biết gì về spin. Chúng nói "hai", và không nói "có spin ngược nhau". Điều đó đến từ nam châm ở @sec:two-spots-on-a-plate, và từ bạc, nơi một electron không có bạn cặp tạo ra hai vệt. Chỉ khi đi cùng nhau, hai kết quả này mới cho định luật ở @sec:spi-which-sign.

**Một câu hỏi ở cuối.** Một công thức lệch 2 % ở helium đã đủ tốt để chọn giữa hai bức tranh. Với lithium, hai bức tranh khác nhau 13 %. Nếu chúng chỉ khác nhau 1 %, công thức phải tốt đến mức nào?
