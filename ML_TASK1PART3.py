def find_optimal_bombing_position(region_map, blast_size):
  
    
    n = len(region_map)
    m = blast_size
    
    
    if n < m:
        raise ValueError(f"Map size ({n}) must be >= blast size ({m})")
    if m % 2 == 0:
        raise ValueError(f"Blast size ({m}) must be odd")
    
    print(f"🛩️  FIGHTER JET BOMBING MISSION 🛩️")
    print(f"Sgt. Vladimir Tupin's Orders: Destroy maximum enemy islands!")
    print(f"Map size: {n}x{n}, Blast region: {m}x{m}")
    print(f"Mission constraint: Bomb must land on ground (1) to detonate!\n")
    
    
    print("📍 REGION MAP (0=Water, 1=Land):")
    print("Y-axis ↑")
    for i in range(n-1, -1, -1):  
        row_display = f"{i} |"
        for j in range(n):
            row_display += f" {region_map[i][j]}"
        print(row_display)
    
    print("   " + "-" * (n*2 + 1))
    print("    " + " ".join([str(i) for i in range(n)]) + " → X-axis")
    print()
    
    best_coordinates = None
    max_damage = 0
    best_destroyed_coords = []
    best_blast_region = []
    
    blast_radius = m // 2  
    
    print("🎯 SCANNING FOR OPTIMAL BOMBING POSITION...")
    print("="*60)
    
    
    for center_y in range(blast_radius, n - blast_radius):
        for center_x in range(blast_radius, n - blast_radius):
            
            
            if region_map[center_y][center_x] != 1:
                continue  
            
           
            damage = 0
            destroyed_coords = []
            blast_region = []
            
          
            for dy in range(-blast_radius, blast_radius + 1):
                blast_row = []
                for dx in range(-blast_radius, blast_radius + 1):
                    map_y = center_y + dy
                    map_x = center_x + dx
                    
                   
                    if 0 <= map_y < n and 0 <= map_x < n:
                        cell_value = region_map[map_y][map_x]
                        blast_row.append(cell_value)
                        
                        if cell_value == 1:  
                            damage += 1
                            destroyed_coords.append((map_x, map_y)) 
                    else:
                        blast_row.append('X')  
                
                blast_region.append(blast_row)
           
            bomb_coordinates = (center_x, center_y)
            
            print(f"Position ({center_x},{center_y}): {damage} islands destroyed")
            
           
            if damage > max_damage:
                max_damage = damage
                best_coordinates = bomb_coordinates
                best_destroyed_coords = destroyed_coords.copy()
                best_blast_region = [row[:] for row in blast_region]
    
    return best_coordinates, max_damage, best_destroyed_coords, best_blast_region

def visualize_bombing_result(region_map, bomb_coords, blast_size, destroyed_coords, blast_region):
    """Visualize the bombing result with detailed analysis."""
    
    n = len(region_map)
    m = blast_size
    blast_radius = m // 2
    
    print(f"\n💥 BOMBING RESULT ANALYSIS 💥")
    print(f"Optimal bombing coordinates: ({bomb_coords[0]}, {bomb_coords[1]})")
    print(f"Total islands destroyed: {len(destroyed_coords)}")
    print(f"Destroyed island coordinates: {sorted(destroyed_coords)}")
    
    
    print(f"\n🎯 BLAST REGION VISUALIZATION:")
    print(f"Bomb center at ({bomb_coords[0]}, {bomb_coords[1]}) marked with ⭐")
    print("Legend: 💥=Destroyed Land, 🌊=Water, ❌=Out of bounds")
    
   
    center_y, center_x = bomb_coords[1], bomb_coords[0]
    
    print("\nBlast Region:")
    for i, row in enumerate(reversed(blast_region)): 
        row_display = ""
        for j, cell in enumerate(row):
            actual_y = center_y + (blast_radius - i)
            actual_x = center_x + (j - blast_radius)
            
            if cell == 'X':
                row_display += "❌ "
            elif cell == 1:
                if (actual_x, actual_y) == bomb_coords:
                    row_display += "⭐ "  
                else:
                    row_display += "💥 "  
            else:
                row_display += "🌊 "  
        print(f"  {row_display}")
    
   
    print(f"\n📋 MISSION REPORT FOR SGT. VLADIMIR TUPIN")
    print("="*50)
    print(f"✅ Mission Status: SUCCESSFUL")
    print(f"🎯 Bomb dropped at coordinates: ({bomb_coords[0]}, {bomb_coords[1]})")
    print(f"💥 Total damage: {len(destroyed_coords)} enemy islands destroyed")
    print(f"🏝️  Destroyed islands at coordinates:")
    
    for i, coord in enumerate(sorted(destroyed_coords), 1):
        print(f"   {i}. Island at ({coord[0]}, {coord[1]})")
    
    print(f"\n🛩️  Pilot ready for next mission, Sir!")

def test_example():
  
    # Example from the problem
    region_map = [
        [1,0,0,0,1], 
        [1,0,1,1,1], 
        [1,1,0,1,1],  
        [1,0,1,1,0], 
        [0,1,0,1,1]  ]
    
    blast_size = 3
    
  
    bomb_coords, max_damage, destroyed_coords, blast_region = find_optimal_bombing_position(
        region_map, blast_size
    )
    
   
    if bomb_coords:
        visualize_bombing_result(
            region_map, bomb_coords, blast_size, destroyed_coords, blast_region
        )
    else:
        print("❌ No valid bombing position found! All potential centers are in water.")
    
    return bomb_coords, max_damage

def create_custom_mission(n, islands_pattern=None):
    """Create a custom mission with specified parameters."""
    
    import random
    
    if islands_pattern:
        region_map = islands_pattern
    else:
       
        region_map = []
        for i in range(n):
            row = []
            for j in range(n):
              
                row.append(1 if random.random() < 0.6 else 0)
            region_map.append(row)
    
    return region_map


if __name__ == "__main__":
    print("🎖️  WELCOME TO FIGHTER JET COMMAND CENTER 🎖️")
    print("Sgt. Vladimir Tupin: 'Pilot, prepare for your mission!'\n")
    
    
    print("📋 EXECUTING EXAMPLE MISSION:")
    bomb_coords, damage = test_example()
    
    print(f"\n🏆 MISSION SUMMARY:")
    if bomb_coords:
        print(f"Best bombing position: ({bomb_coords[0]}, {bomb_coords[1]})")
        print(f"Maximum damage achieved: {damage} islands")
        print("✅ Mission accomplished! Returning to base.")
    else:
        print("❌ Mission failed - no valid bombing positions found!")
    
  