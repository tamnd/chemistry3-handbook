---
title: Hai loại hydrogen
source: content/P6-statistical-thermodynamics/06-the-two-hydrogens/index.md
source_hash: 32faaba7
translator: agent:vi-2026-12
reviewed_by: ""
---

Khí hydrogen (hiđro) hoá lỏng ở 20 K. Hãy nghĩ đến một cái bình hoàn hảo có miệng để ngỏ, không cho chút nhiệt nào lọt vào, và rót đầy hydrogen lỏng mới làm. Một ngày sau, 18 % chất lỏng đã biến mất. Sau mười ngày, hơn một nửa đã biến mất. Bình không rò, cũng chẳng có gì phản ứng. Thế mà chất lỏng vẫn sôi, và muốn sôi thì phải có nhiệt. Nhiệt ấy từ đâu ra?

::: figure fig:oph-opening {fig=p6-06-opening-bottle-that-boils width=1}
Một bình hydrogen lỏng hoàn hảo trong năm ngày khác nhau. Các mực chất lỏng được tính cho một mol chất lỏng mới làm, không có nhiệt từ bên ngoài. Tốc độ nằm sau phép tính ấy thì đã được đo [@woolley1948].
:::

Các con số trong @fig:oph-opening là số tính ra, và không có cái bình nào như thế. Nhưng tốc độ nằm sau chúng là số đo, và những người cất giữ hydrogen lỏng biết rõ sự hao hụt này. Nguyên nhân nằm sẵn trong chất khí đã dùng để làm ra chất lỏng. Hydrogen là hỗn hợp của hai chất khí. Hai khí ấy có cùng nguyên tử, cùng liên kết, cùng khối lượng. Chúng khác nhau ở cách quay mà phân tử được phép có. Suốt một thời gian dài không ai nhận ra điều đó, dù từ năm 1912 đã có một đường cong nói lên nó.

Hydrogen lỏng là việc của những người được đào tạo, trong những phòng thí nghiệm xây riêng cho nó. Chương này chỉ làm việc với nó trên giấy.

::: figure fig:oph-three-views {fig=p6-06-three-views-two-hydrogens width=1}
Ba cách nhìn hydrogen. Trái: một mẫu mà bạn đo được nhiệt dung. Giữa: hai loại phân tử, với hai nam châm nhỏ của hạt nhân cùng chiều hoặc ngược chiều nhau. Phải: hai cái thang của chuyển động quay, một thang có $J$ chẵn, một thang có $J$ lẻ.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- chỉ ra nét nào của nhiệt dung đo được mà không chất khí nào có *một* loại phân tử lại có thể có;
- nói cách quay nào đi với spin nào của hạt nhân, và vì sao;
- tính phần của mỗi loại hydrogen ở bất kì nhiệt độ nào;
- tìm nhiệt dung của mỗi loại, và của một hỗn hợp giữ nguyên thành phần;
- nói sự chuyển chậm chạp từ loại này sang loại kia toả ra bao nhiêu nhiệt;
- nói những phân tử nào khác cũng có hai loại, và vì sao chẳng ai gặp hai loại ấy khi dùng nhiệt kế.

## Bạn đã sẵn sàng chưa?

1. Một phân tử quay ở mức $J$. Mức ấy có bao nhiêu trạng thái, và năng lượng của nó là bao nhiêu?
2. Khi tráo hai electron, thiên nhiên đòi hỏi gì ở hàm của chúng?
3. Hai spin có thể tạo thành bốn hàm nào?
4. Nếu biết năng lượng của một mẫu, nhiệt dung của nó là gì?
5. Vì sao ta chia tổng quay của nitơ cho hai?

Các câu trả lời là: mức ấy có $2J+1$ trạng thái, và năng lượng là $J(J+1)\,k\theta_\mathrm{r}$ (@law:vib-rotor). Hàm phải đổi dấu (@law:spi-antisymmetry). Có ba hàm giữ nguyên dấu, đó là triplet, và một hàm đổi dấu, đó là singlet (@def:spi-singlet-triplet). Nhiệt dung là độ dốc của năng lượng theo nhiệt độ. Nitơ quay nửa vòng thì không sinh ra trạng thái mới (@sec:stp-half-turn).

## Dự đoán

Bạn có khí hydrogen ở 300 K, và bạn làm lạnh nó xuống 20 K trong một phút. Ở mức quay thấp nhất, $J = 0$, bạn sẽ gặp gần như tất cả các phân tử, ba phần tư, hay một phần tư? Hãy viết ra lựa chọn của bạn kèm một lí do. Nếu bạn chờ một năm thì câu trả lời có khác đi không?
