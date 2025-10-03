import numpy as np
import os

def load_obj1(filename):
    temp_vertices = []
    temp_normals = []
    vertex_data = []   
    indices = []
    index_mapping = {}
    with open(filename, 'r') as f:
        lines = f.readlines()
    for line in lines:
        if line.startswith('v '):
            parts = line.strip().split()
            pos = [float(parts[1]), float(parts[2]), float(parts[3])]
            temp_vertices.append(pos)
        elif line.startswith('vn '):
            parts = line.strip().split()
            normal = [float(parts[1]), float(parts[2]), float(parts[3])]
            temp_normals.append(normal)           

    for line in lines:
        if line.startswith('f '):
            parts = line.strip().split()[1:]
            face_indices = []
            for part in parts:
                vals = part.split('/')
                v_idx = int(vals[0]) - 1
                vn_idx = None
                if len(vals) >= 3 and vals[2] != '':
                    vn_idx = int(vals[2]) - 1
                elif len(vals) == 2:
                    vn_idx = int(vals[1]) - 1
                key = (v_idx, vn_idx)
                if key not in index_mapping:
                    pos = temp_vertices[v_idx]
                    if vn_idx is not None and vn_idx < len(temp_normals):
                        norm = temp_normals[vn_idx]
                    else:
                        norm = [0.0, 0.0, 0.0]
                    vertex_data.extend(pos + norm)
                    index_mapping[key] = len(vertex_data) // 6 - 1
                face_indices.append(index_mapping[key])
            for i in range(1, len(face_indices) - 1):
                indices.extend([face_indices[0], face_indices[i], face_indices[i+1]])

    vertices_np = np.array(vertex_data, dtype=np.float32)
    indices_np = np.array(indices, dtype=np.uint32)      

    return {"vertices": vertices_np, "indices": indices_np} 




#assets/objects/models/transporter.obj
transporter_filename = "assets\\objects\\models\\transporter.obj"
model_data = load_obj1(transporter_filename)
position = [0.0, 0.0, 0.0]
rotation = [0.0, 0.0, 0.0] 
scale = [5.0, 5.0, 5.0]
#[0.2, 0.2, 1.0, 1.0] 
colour = [160/255, 153/255, 165/255, 1.0] 
view = 1   


transporter_properties = {
    "vertices": model_data["vertices"],
    "indices": model_data["indices"],
    "position": np.array(position, dtype=np.float32),
    "rotation": np.array(rotation, dtype=np.float32),
    "scale": np.array(scale, dtype=np.float32),
    "colour": np.array(colour, dtype=np.float32),
    "view": view
}

planet_filename = "assets\\objects\\models\\planet.obj"
planet_model_data = load_obj1(planet_filename)
planet_position = [0.0, 0.0, 0.0]
planet_rotation = [0.0, 0.0, 0.0] 
planet_scale = [200.0, 200.0, 200.0]
planet_colour = [0.5, 0.5, 0.5, 1.0] 

planet_properties = {
    "vertices": planet_model_data["vertices"],
    "indices": planet_model_data["indices"],
    "position": np.array(planet_position, dtype=np.float32),
    "rotation": np.array(planet_rotation, dtype=np.float32),
    "scale": np.array(planet_scale, dtype=np.float32),
    "colour": np.array(planet_colour, dtype=np.float32)
}

spaceStation_filename = "assets\\objects\\models\\spacestation.obj"
spaceStation_model_data = load_obj1(spaceStation_filename)
spaceStation_position = [0.0, 0.0, 0.0]
spaceStation_rotation = [0.0, 0.0, 0.0] 
spaceStation_scale = [10.0, 10.0, 10.0]
spaceStation_colour = [0.8, 0.8, 0.8, 1.0] 

station_properties = {
    "vertices": spaceStation_model_data["vertices"],
    "indices": spaceStation_model_data["indices"],
    "position": np.array(spaceStation_position, dtype=np.float32),
    "rotation": np.array(spaceStation_rotation, dtype=np.float32),
    "scale": np.array(spaceStation_scale, dtype=np.float32),
    "colour": np.array(spaceStation_colour, dtype=np.float32)
}


pirate_filename = "assets\\objects\\models\\pirate.obj"
pirate_model_data = load_obj1(pirate_filename)
pirate_position = [0.0, 0.0, 0.0]
pirate_rotation = [0.0, 0.0, 0.0] 
pirate_scale = [5.0, 5.0, 5.0]
pirate_colour = [1.0, 0.2, 0.2, 1.0] 
pirate_view = 1

pirate_properties = {
    "vertices": pirate_model_data["vertices"],
    "indices": pirate_model_data["indices"],
    "position": np.array(pirate_position, dtype=np.float32),
    "rotation": np.array(pirate_rotation, dtype=np.float32),
    "scale": np.array(pirate_scale, dtype=np.float32),
    "colour": np.array(pirate_colour, dtype=np.float32),
    "view": pirate_view
}