def split(stable, candidate, share):
    if stable == candidate or type(share) != int or not 0 <= share <= 100:
        raise ValueError("use distinct revisions and a whole percentage")
    return {stable: 100 - share, candidate: share}


if __name__ == "__main__":
    assert split("a","b",5) == {"a":95,"b":5}
    assert split("a","b",0)["a"] == 100
    assert split("a","b",100)["a"] == 0
    print("All examples passed")
