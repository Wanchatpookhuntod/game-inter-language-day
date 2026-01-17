import math
import cv2
import numpy as np

class Calculate:

    thumb = [4, 0, 1, 2, 3]
    index = [8, 0, 5, 6, 7]
    middle = [12, 0, 9, 10, 11]
    ring = [16 ,0,  13, 14, 15]
    pinky = [20, 0, 17, 18, 19]

    def angle_2D(self, a, b, c):
        # Calculate lengths of sides using Euclidean distance formula
        AB = math.sqrt((b[0] - a[0]) ** 2 + (b[2] - a[2]) ** 2)
        BC = math.sqrt((c[0] - b[0]) ** 2 + (c[2] - b[2]) ** 2)
        CA = math.sqrt((a[0] - c[0]) ** 2 + (a[2] - c[2]) ** 2)

        # Apply cosine rule to find angle B
        cos_B = (AB ** 2 + BC ** 2 - CA ** 2) / (2 * AB * BC)
        angle_B_degrees = math.degrees(math.acos(cos_B))
        return angle_B_degrees

    def angle_3D(self, a, b, c):
        # Calculate vectors AB and BC
        AB = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
        BC = (c[0] - b[0], c[1] - b[1], c[2] - b[2])

        # Calculate the dot product of vectors AB and BC
        dot_product = AB[0] * BC[0] + AB[1] * BC[1] + AB[2] * BC[2]

        # Calculate the magnitudes of vectors AB and BC
        magnitude_AB = math.sqrt(AB[0] ** 2 + AB[1] ** 2 + AB[2] ** 2)
        magnitude_BC = math.sqrt(BC[0] ** 2 + BC[1] ** 2 + BC[2] ** 2)

        # Apply the cosine rule to find angle B
        cos_B = dot_product / (magnitude_AB * magnitude_BC)
        angle_B_degrees = math.degrees(math.acos(cos_B))
        return angle_B_degrees


    def angle(self, a, b, c): # calculat angle finger
        # Calculate vectors AB and BC
        AB = (b.x - a.x, b.y - a.y, b.z - a.z)
        BC = (c.x - b.x, c.y - b.y, c.z - b.z)

        # Calculate the dot product of vectors AB and BC
        dot_product = AB[0] * BC[0] + AB[1] * BC[1] + AB[2] * BC[2]

        # Calculate the magnitudes of vectors AB and BC
        magnitude_AB = math.sqrt(AB[0] ** 2 + AB[1] ** 2 + AB[2] ** 2)
        magnitude_BC = math.sqrt(BC[0] ** 2 + BC[1] ** 2 + BC[2] ** 2)

        # Apply the cosine rule to find angle B
        cos_B = dot_product / (magnitude_AB * magnitude_BC)
        angle_B_degrees = math.degrees(math.acos(cos_B))
        return angle_B_degrees

    def angle_vector(self, coord, idx): # return angle finge, input vector, list idx finger
        angle = []
        for i in range(len(idx)): # 5
            id_0 = idx[i - len(idx)] # 5 - 5 = 0
            id_1 = idx[(i + 1) - len(idx)] # 6 - 5 = 1
            id_2 = idx[(i + 2) - len(idx)] # 7 - 5 = 2
            angle.append(self.angle(coord[id_0], coord[id_1], coord[id_2])) #
        return angle

    def angle_finger(self, coord, idx, vector="2d"): # return angle finge, input vector, list idx finger
        if vector == "2d":
            angle = []
            for i in range(len(idx)):
                id_0 = idx[i - len(idx)]
                id_1 = idx[(i + 1) - len(idx)]
                id_2 = idx[(i + 2) - len(idx)]
                angle.append(angle_2D(coord[id_0], coord[id_1], coord[id_2]))
            return angle

        elif vector == "3d":
            angle = []
            for i in range(len(idx)):
                id_0 = idx[i - len(idx)]
                id_1 = idx[(i + 1) - len(idx)]
                id_2 = idx[(i + 2) - len(idx)]
                angle.append(angle_3D(coord[id_0], coord[id_1], coord[id_2]))
            return angle

    def figers_different(self, angle_figer): # return ค่ามุมแตกต่างทุกข้อต่อของนิ้วผ่านค่า มุมของนิ้ว
        diff = [angle - np.mean(angle_figer) for angle in angle_figer]
        return diff

    def idx_different(self, angle_figer, idx): # return ค่ามุมแตกต่างของข้อต่อที่กำหนด ผ่านค่าของนิ้ว
        dif_angle = []
        diff = angle_figer[idx] - np.mean(angle_figer)
        return diff

    def diff_angle(self, coord, idx=4): # return ค่ามุมแตกต่างของข้อต่อที่กำหนด ผ่านค่า vector
        dif_angle = []
        for id_f in [self.thumb, self.index, self.middle, self.ring, self.pinky]:
            angle = self.angle_vector(coord, id_f)
            diff = self.idx_different(angle, idx)
            dif_angle.append(diff)
        return dif_angle

    def drawing(self, img, coords, COLORPOINT, COLORLINE): # drawing hand landmark
        h, w = img.shape[:2]
        center = lambda vec: (int(vec.x * w), int(vec.y * h))
        vers = [center(coord) for coord in coords]

        LINE_WIDTH = 2

        cv2.line(img, vers[0], vers[1],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[1], vers[2],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[2], vers[3],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[3], vers[4],COLORLINE, LINE_WIDTH)

        cv2.line(img, vers[0], vers[5],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[5], vers[6],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[6], vers[7],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[7], vers[8],COLORLINE, LINE_WIDTH)

        cv2.line(img, vers[0], vers[9],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[9], vers[10],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[10], vers[11],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[11], vers[12],COLORLINE, LINE_WIDTH)

        cv2.line(img, vers[0], vers[13],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[13], vers[14],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[14], vers[15],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[15], vers[16],COLORLINE, LINE_WIDTH)

        cv2.line(img, vers[0], vers[17],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[17], vers[18],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[18], vers[19],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[19], vers[20],COLORLINE, LINE_WIDTH)

        cv2.line(img, vers[5], vers[9],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[9], vers[13],COLORLINE, LINE_WIDTH)
        cv2.line(img, vers[13], vers[17],COLORLINE, LINE_WIDTH)


        for num, ver in enumerate(vers):
            cv2.circle(img, (ver[0], ver[1]), 4, COLORLINE, 2)
            cv2.circle(img, (ver[0], ver[1]), 4, COLORPOINT, -1)
            cv2.putText(img, f"{num}", (ver[0]+2, ver[1]+2), cv2.QT_FONT_NORMAL, .6, (255,255,255), 6)
            cv2.putText(img, f"{num}", (ver[0]+2, ver[1]+2), cv2.QT_FONT_NORMAL, .6, (0,0,0), 2)

def angle_2D(a, b, c):
    # Calculate lengths of sides using Euclidean distance formula
    AB = math.sqrt((b[0] - a[0])**2 + (b[2] - a[2])**2)
    BC = math.sqrt((c[0] - b[0])**2 + (c[2] - b[2])**2)
    CA = math.sqrt((a[0] - c[0])**2 + (a[2] - c[2])**2)

    # Apply cosine rule to find angle B
    cos_B = (AB**2 + BC**2 - CA**2) / (2 * AB * BC)
    angle_B_degrees = math.degrees(math.acos(cos_B))
    return angle_B_degrees

def angle_3D(a, b, c):
    # Calculate vectors AB and BC
    AB = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
    BC = (c[0] - b[0], c[1] - b[1], c[2] - b[2])

    # Calculate the dot product of vectors AB and BC
    dot_product = AB[0] * BC[0] + AB[1] * BC[1] + AB[2] * BC[2]

    # Calculate the magnitudes of vectors AB and BC
    magnitude_AB = math.sqrt(AB[0] ** 2 + AB[1] ** 2 + AB[2] ** 2)
    magnitude_BC = math.sqrt(BC[0] ** 2 + BC[1] ** 2 + BC[2] ** 2)

    # Apply the cosine rule to find angle B
    cos_B = dot_product / (magnitude_AB * magnitude_BC)
    angle_B_degrees = math.degrees(math.acos(cos_B))
    return angle_B_degrees

def cale_angle(coord, idx, vector="2d"):
    id0, id1, id2, id3, id4 = idx

    if vector == "2d":
        angle_0 = angle_2D(coord[id0], coord[id1], coord[id2])
        angle_1 = angle_2D(coord[id1], coord[id2], coord[id3])
        angle_2 = angle_2D(coord[id2], coord[id3], coord[id4])
        angle_3 = angle_2D(coord[id3], coord[id4], coord[id0])
        angle_4 = angle_2D(coord[id4], coord[id0], coord[id1])
        return  angle_0, angle_1, angle_2, angle_3, angle_4

    elif vector == "3d":
        angle_0 = angle_3D(coord[id0], coord[id1], coord[id2])
        angle_1 = angle_3D(coord[id1], coord[id2], coord[id3])
        angle_2 = angle_3D(coord[id2], coord[id3], coord[id4])
        angle_3 = angle_3D(coord[id3], coord[id4], coord[id0])
        angle_4 = angle_3D(coord[id4], coord[id0], coord[id1])
        return angle_0, angle_1, angle_2, angle_3, angle_4




if __name__ == '__main__':
    idx = [20, 0, 17, 18, 19]
    for i in range(len(idx)):
        print(f'{i} - {len(idx)}')


        print(idx[i-len(idx)], idx[(i+1)-len(idx)], idx[(i+2)-len(idx)])


    # x = [(idx[i-5], idx[(i+1)-5], idx[(i+2)-5]) for i in range(len(idx))]
    # print(x)

